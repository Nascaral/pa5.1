from pathlib import Path
import json
from argparse import ArgumentParser

def main():
    results_file = Path("/autograder/results/results.json")
    timing_directory = Path("/autograder/timing")

    parser = ArgumentParser(
        prog="merge_results",
        description="Merges timing results into the main results JSON.",
    )
    parser.add_argument('-d', '--default', nargs='+', type=str, help='Default leaderboard items to add.')
    args = parser.parse_args()

    with open(results_file, "r", encoding="utf8") as f:
        results = json.load(f)

    default_items = set(args.default or [])

    results["leaderboard"] = []
    for timing_file in timing_directory.glob("*.json"):
        with open(timing_file, "r", encoding="utf8") as f:
            try:
                timing_data = json.load(f)
                platform = timing_data["platform"]
                execution_time = timing_data["execution_time_ms"]

                results["leaderboard"].append({
                    "name": f"{platform} (ms)",
                    "value": round(execution_time, 2),
                    "order": "asc"
                })

                if platform in default_items:
                    default_items.remove(platform)
            except:
                print("\n".join(f.readlines()))

    for item in default_items:
        results["leaderboard"].append({
            "name": f"{item} (ms)",
            "value": -1,
            "order": "asc"
        })

    with open(results_file, "w", encoding="utf8") as f:
        json.dump(results, f, indent=4)

if __name__ == "__main__":
    main()