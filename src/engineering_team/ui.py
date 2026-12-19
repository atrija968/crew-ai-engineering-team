#!/usr/bin/env python
"""Gradio frontend to run the EngineeringTeam crew and inspect generated artifacts."""

import os
from pathlib import Path

import gradio as gr
from dotenv import load_dotenv

from engineering_team.crew import EngineeringTeam
from engineering_team.main import (
    DEFAULT_CLASS_NAME,
    DEFAULT_MODULE_NAME,
    DEFAULT_REQUIREMENTS,
)
from engineering_team.tools.telegram_tool import send_telegram_notification

load_dotenv()


def _read_file(path: Path) -> str:
    if path.exists():
        return path.read_text(encoding="utf-8")
    return f"File not generated: {path}"


def run_engineering_crew(
    requirements: str,
    module_name: str,
    class_name: str,
    model_name: str,
):
    """Kick off the EngineeringTeam crew and return status plus generated file contents."""
    module_name = module_name.strip() or DEFAULT_MODULE_NAME
    if not module_name.endswith(".py"):
        module_name = f"{module_name}.py"
    class_name = class_name.strip() or DEFAULT_CLASS_NAME

    if model_name.strip():
        os.environ["MODEL"] = model_name.strip()

    os.makedirs("output", exist_ok=True)
    inputs = {
        "requirements": requirements.strip() or DEFAULT_REQUIREMENTS,
        "module_name": module_name,
        "class_name": class_name,
    }

    try:
        result = EngineeringTeam().crew().kickoff(inputs=inputs)
        out = Path("output")
        design_md = _read_file(out / f"{module_name}_design.md")
        backend_py = _read_file(out / module_name)
        frontend_py = _read_file(out / "app.py")
        tests_py = _read_file(out / f"test_{module_name}")
        status = f"Completed successfully.\n\nNotification result: {result.raw}"
        return status, design_md, backend_py, frontend_py, tests_py
    except Exception as exc:
        err_msg = f"EngineeringTeam run failed for {module_name}: {exc}"
        send_telegram_notification(err_msg)
        return err_msg, "", "", "", ""


def build_interface() -> gr.Blocks:
    with gr.Blocks(title="EngineeringTeam Crew (Gemini + Telegram)") as demo:
        gr.Markdown(
            "# EngineeringTeam Crew\n"
            "Powered by **CrewAI**, **Google Gemini**, and **Telegram** notifications."
        )

        with gr.Row():
            with gr.Column(scale=2):
                requirements_input = gr.Textbox(
                    label="Software Requirements",
                    value=DEFAULT_REQUIREMENTS.strip(),
                    lines=10,
                )
            with gr.Column(scale=1):
                module_input = gr.Textbox(
                    label="Module Filename",
                    value=DEFAULT_MODULE_NAME,
                )
                class_input = gr.Textbox(
                    label="Primary Class Name",
                    value=DEFAULT_CLASS_NAME,
                )
                model_input = gr.Dropdown(
                    label="Gemini Model",
                    choices=[
                        "gemini/gemini-3.5-flash-lite",
                        "gemini/gemini-3.5-pro",
                    ],
                    value=os.getenv("MODEL", "gemini/gemini-3.5-flash-lite"),
                    allow_custom_value=True,
                )
                run_btn = gr.Button("Run Engineering Team", variant="primary")

        status_output = gr.Textbox(label="Run & Telegram Status", lines=3)

        with gr.Tabs():
            with gr.Tab("Design Doc"):
                design_output = gr.Markdown()
            with gr.Tab("Backend Code"):
                backend_output = gr.Code(language="python")
            with gr.Tab("Generated Gradio App"):
                frontend_output = gr.Code(language="python")
            with gr.Tab("Unit Tests"):
                tests_output = gr.Code(language="python")

        run_btn.click(
            fn=run_engineering_crew,
            inputs=[requirements_input, module_input, class_input, model_input],
            outputs=[
                status_output,
                design_output,
                backend_output,
                frontend_output,
                tests_output,
            ],
        )

    return demo


def launch():
    demo = build_interface()
    demo.launch()


if __name__ == "__main__":
    launch()
