import argparse
import json
from pathlib import Path

from badges import earned_badges


def main():
    parser = argparse.ArgumentParser(description="Publish the earned badges as JSON")
    parser.add_argument("--events", type=Path, default=Path("example-events.json"))
    parser.add_argument("--output", type=Path, default=Path("public/badges.json"))
    args = parser.parse_args()
    events = json.loads(args.events.read_text(encoding="utf-8"))
    badges = earned_badges(events)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(badges, ensure_ascii=False, indent=2) + "\n",
                           encoding="utf-8")
    print(f"Published {len(badges)} badge(s) to {args.output}")


if __name__ == "__main__":
    main()
