from __future__ import annotations

import argparse
from pathlib import Path

from rich import print

from graph.graph import build_graph



def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run DCMA Schedule Review Assistant")
    parser.add_argument(
        "--schedule",
        type=str,
        required=True,
        help="Path to the schedule PDF to review.",
    )
    parser.add_argument(
        "--question",
        type=str,
        default="Review this schedule against DCMA-style quality rules and explain total float, critical path reliability, open ends, constraint usage, and major forecast risks.",
        help="Optional review instruction.",
    )
    parser.add_argument(
        "--output",
        type=str,
        default="",
        help="Optional path to save the generated review as a .md or .txt file.",
    )
    return parser.parse_args()



def main() -> None:
    args = parse_args()
    schedule_path = Path(args.schedule)
    if not schedule_path.exists():
        raise FileNotFoundError(f"Schedule PDF not found: {schedule_path}")

    app = build_graph()
    result = app.invoke(
        {
            "schedule_pdf_path": str(schedule_path),
            "question": args.question,
        }
    )

    report = result["report"]
    print("\n[bold green]=== SCHEDULE REVIEW REPORT ===[/bold green]\n")
    print(report)

    if args.output:
        output_path = Path(args.output)
        output_path.write_text(report, encoding="utf-8")
        print(f"\n[bold cyan]Report saved to:[/bold cyan] {output_path}")


if __name__ == "__main__":
    main()
