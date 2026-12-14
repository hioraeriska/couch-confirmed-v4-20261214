import os
from pathlib import Path

LINE = (
    "Tell Mara her 11:58 'omw' came from the couch; I'm at 3%, "
    "the couch has confirmed it, and we're both leaving her on read."
)


def main():
    # One deadpan verdict from a battery at 3%, written for the judge.
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
