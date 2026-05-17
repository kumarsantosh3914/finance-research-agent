import os
from datetime import datetime
from financial_researcher.crew import FinancialResearcher

# Create output directory if it doesn't exist
os.makedirs('output', exist_ok=True)

def run():
    """
    Run the crew.
    """
    inputs = {
        'company': 'Anthropic',
    }

    # Create and run crew
    result = FinancialResearcher().crew().kickoff(inputs=inputs)

    # Print the result
    print("\n\n=== FINAL REPORT ===\n\n")
    print(result.raw)

    print("\n\nReport has been saved to output/report.md")

if __name__ == "__main__":
    run()