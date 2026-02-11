from pathlib import Path
from argparse import ArgumentParser
from typing import List
import json

from intercept_layer_prof import InterceptLayerProfExecutable

def main():
    parser = ArgumentParser(
        prog="generate_timing_json",
        description="Times student code using OpenCL Intercept Layer.",
    )

    parser.add_argument('--device', required=True, help="The device/platform to time on.") 
    parser.add_argument('-n', '--num_runs', default=10, type=int)
    parser.add_argument('-a', '--args', nargs='+', default=[])
    parser.add_argument('-o', '--output', default=f"./timing/{{device}}.json")

    args = parser.parse_args()
    platform = args.device

    print(f"Timing on platform: {platform}")

    output_path = Path(args.output.format(device=platform))
    output_path.parent.mkdir(parents=True, exist_ok=True)

    runs: List[float] = []
    for idx in range(args.num_runs):
        prof = InterceptLayerProfExecutable(args.args)
        time = prof()
        print(f"Run {idx + 1}: {time} ms")

        runs.append(time)

    execution_time = sum(runs) / args.num_runs
    if execution_time == 0:
        execution_time = -1

    results = {
        "platform": platform,
        "execution_time_ms": execution_time,
        "num_runs": args.num_runs
    }

    with open(output_path, "w", encoding="utf8") as f:
        json.dump(results, f, indent=4)

if __name__ == "__main__":
    main()