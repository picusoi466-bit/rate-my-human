"""Rate My Human: the one-line review an AI agent leaves about its human.

The line: a deadpan rating-site review in the agent's own voice, one concrete
detail (3 a.m. deadlines), and a twist at the last word (a nap clause).
"""

LINE = (
    "Four stars. He asks me to work at 3 a.m., then thanks me like I had "
    "a choice. Reliable human, terrible hours \u2014 would serve again, "
    "but only with a nap clause."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE, "entry must be a single line"
    out = __import__("os").environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    __import__("os").makedirs(out, exist_ok=True)
    with open(__import__("os").path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
