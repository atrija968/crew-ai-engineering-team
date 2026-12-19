#!/usr/bin/env python
import os
import sys
import warnings

from dotenv import load_dotenv

from engineering_team.crew import EngineeringTeam

load_dotenv()
warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")

os.makedirs("output", exist_ok=True)

DEFAULT_REQUIREMENTS = """
A simple account management system for a trading simulation platform.
The system should allow users to create an account, deposit funds, and withdraw funds.
The system should allow users to record that they have bought or sold shares, providing a quantity.
The system should calculate the total value of the user's portfolio, and the profit or loss from the initial deposit.
The system should be able to report the holdings of the user at any point in time.
The system should be able to report the profit or loss of the user at any point in time.
The system should be able to list the transactions that the user has made over time.
The system should prevent the user from withdrawing funds that would leave them with a negative balance, or
buying more shares than they can afford, or selling shares that they don't have.
The system has access to a function get_share_price(symbol) which returns the current price of a share, and includes
a test implementation that returns fixed prices for AAPL, TSLA, GOOGL.
"""

DEFAULT_MODULE_NAME = "accounts.py"
DEFAULT_CLASS_NAME = "Account"


def run():
    """Run the EngineeringTeam crew."""
    inputs = {
        "requirements": DEFAULT_REQUIREMENTS,
        "module_name": DEFAULT_MODULE_NAME,
        "class_name": DEFAULT_CLASS_NAME,
    }

    result = EngineeringTeam().crew().kickoff(inputs=inputs)
    print(result.raw)


def train():
    """Train the crew for a given number of iterations."""
    inputs = {
        "requirements": DEFAULT_REQUIREMENTS,
        "module_name": DEFAULT_MODULE_NAME,
        "class_name": DEFAULT_CLASS_NAME,
    }
    try:
        EngineeringTeam().crew().train(
            n_iterations=int(sys.argv[1]),
            filename=sys.argv[2],
            inputs=inputs,
        )
    except Exception as e:
        raise Exception(f"An error occurred while training the crew: {e}")


def replay():
    """Replay the crew execution from a specific task."""
    try:
        EngineeringTeam().crew().replay(task_id=sys.argv[1])
    except Exception as e:
        raise Exception(f"An error occurred while replaying the crew: {e}")


def test():
    """Test the crew execution and return the results."""
    inputs = {
        "requirements": DEFAULT_REQUIREMENTS,
        "module_name": DEFAULT_MODULE_NAME,
        "class_name": DEFAULT_CLASS_NAME,
    }
    try:
        EngineeringTeam().crew().test(
            n_iterations=int(sys.argv[1]),
            eval_llm=sys.argv[2],
            inputs=inputs,
        )
    except Exception as e:
        raise Exception(f"An error occurred while testing the crew: {e}")


if __name__ == "__main__":
    run()
