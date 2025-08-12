#!/usr/bin/env python
import sys
import warnings
from datetime import datetime

from travel_agent.crew import WeekendFunPlanner

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")

def run():
    city = input("Enter the city (e.g., Phoenix, AZ): ").strip()
    trip_date = input("Enter the trip date (YYYY-MM-DD): ").strip()

    # Validate date format early
    try:
        datetime.strptime(trip_date, "%Y-%m-%d")
    except ValueError:
        print("Invalid date format. Please use YYYY-MM-DD.")
        return

    inputs = {
        'city': city,
        'trip_date': trip_date,
        'current_year': str(datetime.now().year)
    }

    print(f"Running WeekendFunPlanner with inputs: {inputs}")  # debug print

    try:
        result = WeekendFunPlanner().crew().kickoff(inputs=inputs)
        print("\n--- Weekend Fun Planner Results ---")
        print(result)
    except Exception as e:
        print(f"An error occurred while running the crew: {e}")

def train():
    city = input("Enter the city for training: ").strip()
    trip_date = input("Enter the trip date (YYYY-MM-DD): ").strip()
    n_iterations = int(input("Enter number of training iterations: ").strip())
    filename = input("Enter filename to save training data: ").strip()

    # Validate date format early
    try:
        datetime.strptime(trip_date, "%Y-%m-%d")
    except ValueError:
        print("Invalid date format. Please use YYYY-MM-DD.")
        return

    inputs = {
        "city": city,
        'trip_date': trip_date,
        'current_year': str(datetime.now().year)
    }
    try:
        WeekendFunPlanner().crew().train(
            n_iterations=n_iterations,
            filename=filename,
            inputs=inputs
        )
        print("Training completed successfully.")
    except Exception as e:
        print(f"An error occurred while training the crew: {e}")

def replay():
    task_id = input("Enter the task ID to replay: ").strip()
    try:
        WeekendFunPlanner().crew().replay(task_id=task_id)
    except Exception as e:
        print(f"An error occurred while replaying the crew: {e}")

def test():
    city = input("Enter the city for testing: ").strip()
    trip_date = input("Enter the trip date (YYYY-MM-DD): ").strip()
    n_iterations = int(input("Enter number of test iterations: ").strip())
    eval_llm = input("Enter evaluation LLM: ").strip()

    # Validate date format early
    try:
        datetime.strptime(trip_date, "%Y-%m-%d")
    except ValueError:
        print("Invalid date format. Please use YYYY-MM-DD.")
        return

    inputs = {
        "city": city,
        "trip_date": trip_date,
        "current_year": str(datetime.now().year)
    }

    try:
        result = WeekendFunPlanner().crew().test(
            n_iterations=n_iterations,
            eval_llm=eval_llm,
            inputs=inputs
        )
        print("\n--- Test Results ---")
        print(result)
    except Exception as e:
        print(f"An error occurred while testing the crew: {e}")

if __name__ == "__main__":
    # Example entry point; you can change this as per your usage
    run()
