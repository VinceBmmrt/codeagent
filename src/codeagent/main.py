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
    inputs = {
        'assignment': 'Write a Python script that fetches the current weather for a given city.',
    }
    
    try:
        Codeagent().crew().kickoff(inputs=inputs)
    except Exception as e:
        raise Exception(f"An error occurred while running the crew: {e}")

