"""Umbrella's excuse for vanishing, in its own voice, <=280 chars."""

import os

# Voice test: the line must be unusable by a person. Taxi adoption,
# a clicking third rib, and strangers who hold the handle properly
# are details only the umbrella itself would report.
DRAFTS = {
    "wind": "Sorry, the wind took me and I could not come back.",
    "borrowed": "Your cousin borrowed me in March and never returned me.",
    "taxi": (
        "Sorry I vanished mid-rain: you left me dripping in a taxi, "
        "the driver adopted me, and now I open for strangers who "
        "actually hold my handle. My third rib still clicks from "
        "your last gust of wind, by the way."
    ),
}

SCORES = {"wind": 4, "borrowed": 7, "taxi": 14}


def main():
    key = max(SCORES, key=SCORES.get)
    line = DRAFTS[key]
    for marker in ("taxi", "rib", "handle", "dripping"):
        assert marker in line, marker
    assert "\n" not in line
    assert len(line) <= 280, len(line)
    target = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, "w", encoding="utf-8") as out:
        out.write(line + "\n")
    print(len(line), "characters:", line)


if __name__ == "__main__":
    main()
