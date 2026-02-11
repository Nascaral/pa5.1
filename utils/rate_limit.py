import json
from datetime import datetime, timedelta
from typing import Dict

from metadata import Metadata

if __name__ == "__main__":
    print("Checking for previous submissions.")

    metadata = Metadata()

    most_recent_submission_time: datetime = datetime.fromisoformat(metadata.most_recent_submission["submission_time"])
    print(most_recent_submission_time)
    if datetime.now(most_recent_submission_time.tzinfo) <= (most_recent_submission_time + timedelta(hours=1)):
        with open('results/results.json', 'w') as f:
            results: Dict = metadata.most_recent_submission["results"]
            results["output"] = f"You are only allowed one submission per hour. Using results from run occuring at {most_recent_submission_time}.\n"

            if "tests" not in results:
                results["tests"] = [
                    {
                        "name": "Previous submission did not complete tests.",
                        "max_score": 0.0,
                        "score": 0.0,
                        "output": "Previous submission did not complete tests, so no tests to show."
                    }
                ]

            json = json.dump(results, f)