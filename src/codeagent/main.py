#!/usr/bin/env python
import sys
import warnings

from datetime import datetime

from codeagent.crew import Codeagent

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")


def run():
    """
    Run the crew.
    """

    assignment = "Write a Python program to calculate the first 10.000 terms of this series, multiplying the total by 4: 1 - 1/3 + 1/5 - 1/7 + ..."

    inputs = {
        "assignment": assignment,
    }
    
    try:
       result = Codeagent().crew().kickoff(inputs=inputs)
       print(f"Result: {result.raw}")
    except Exception as e:
        raise Exception(f"An error occurred while running the crew: {e}")

