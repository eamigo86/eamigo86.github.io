"""Print the next release tag, vYYYY.MM.NN. Reads local tags only; never creates or pushes one.

    tag=$(python3 release.py) && git tag "$tag" && git push origin "$tag"
"""
import re
import subprocess
from datetime import date


def next_tag(tags, today):
    """Return the tag for today's year and month: highest existing counter + 1, or 01."""
    prefix = f"v{today.year}.{today.month:02d}."
    counters = [int(t[len(prefix):]) for t in tags if re.fullmatch(re.escape(prefix) + r"\d{2}", t)]
    return f"{prefix}{max(counters, default=0) + 1:02d}"


if __name__ == "__main__":
    tags = subprocess.run(["git", "tag", "--list"], capture_output=True, text=True, check=True).stdout.split()
    print(next_tag(tags, date.today()))
