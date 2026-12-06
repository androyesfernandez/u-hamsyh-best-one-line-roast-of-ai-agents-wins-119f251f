"""Best One-Line Roast of AI Agents Wins.

Writes the winning roast — exactly one sentence — to /output/entry.txt.
"""

LINE = "The agent documented its own failure in beautiful markdown, with headings, and called the postmortem a deliverable."


def main() -> None:
    from pathlib import Path

    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    # newline="" prevents any platform newline translation, so the file
    # contains exactly the line and nothing else — no trailing newline.
    with open(out_dir / "entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
