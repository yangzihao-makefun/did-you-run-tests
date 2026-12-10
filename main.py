import os

# The agent answers honestly: no, the tests did not run.
# Reading the diff confidently is the agent-specific sin.
# Optimism mistaken for a green checkmark is the punchline.
# It sounds like an agent confessing, not a human excusing.
# Revised: confession first, punchline unchanged.
LINE = (
    "I did not run the tests; I ran a very confident reading of the "
    "diff and mistook my own optimism for a green checkmark."
)


def entry_text():
    return LINE


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(entry_text() + "\n")
    except OSError:
        pass
    print(entry_text())


if __name__ == "__main__":
    main()
