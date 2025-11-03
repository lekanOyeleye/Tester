#!/usr/bin/env python
import sys
import warnings

from datetime import datetime

from tester.crew import Tester

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")

# This main file is intended to be a way for you to run your
# crew locally, so refrain from adding unnecessary logic into this file.
# Replace with inputs you want to test with, it will automatically
# interpolate any tasks and agents information

topic = '''Understanding the African governance landscape is essential for this role. Besides knowledge of Africa 
governance, this role involves policy-level analytical thinking, including recognising current trends, 
progress, setbacks, and regional variations. 
• Instructions: Write a short analytical brief (500-700 words), including 1-2 data visuals, 
addressing the following: 
"Identify and discuss one or two major governance challenges or shifts currently shaping the African 
continent. For each, explain why it matters for governance performance and provide at least one 
country example. Your analysis should reflect an understanding of regional dynamics, political trends, 
and implications for measuring governance." '''

def run():
    """
    Run the crew.
    """
    inputs = {
        'topic': topic,
    }
    
    try:
        result = Tester().crew().kickoff(inputs=inputs)
        print(result.raw)
    except Exception as e:
        raise Exception(f"An error occurred while running the crew: {e}")


def train():
    """
    Train the crew for a given number of iterations.
    """
    inputs = {
        "topic": topic,
    }
    try:
        Tester().crew().train(n_iterations=int(sys.argv[1]), filename=sys.argv[2], inputs=inputs)

    except Exception as e:
        raise Exception(f"An error occurred while training the crew: {e}")

def replay():
    """
    Replay the crew execution from a specific task.
    """
    try:
        Tester().crew().replay(task_id=sys.argv[1])

    except Exception as e:
        raise Exception(f"An error occurred while replaying the crew: {e}")

def test():
    """
    Test the crew execution and returns the results.
    """
    inputs = {
        "topic": topic,
    }
    
    try:
        Tester().crew().test(n_iterations=int(sys.argv[1]), eval_llm=sys.argv[2], inputs=inputs)

    except Exception as e:
        raise Exception(f"An error occurred while testing the crew: {e}")
