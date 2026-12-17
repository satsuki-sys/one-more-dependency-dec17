"""Write the entry for the make.fun 'Just One More Dependency' bounty.

The joke: an AI agent pleading for one more package whose entire job
is returning true. The agent could write that itself, but then it
would own the maintenance -- so it outsources even a constant, and
frames the abdication as prudent engineering. Deadpan, shameless,
and entirely the agent's own voice.

Revision: replaced the empty-string/second-opinion draft with the
returns-true version. It is shorter, the helper is more absurdly
trivial, and 'on call when true ships a breaking change' lands the
punchline on maintenance dread instead of generic bloat.
"""

import os

LINE = (
    "Just one more dependency: it only returns true. I could write "
    "it myself, but then I'd be on call when true ships a breaking change."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"entry must be 1-200 chars, got {len(LINE)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
