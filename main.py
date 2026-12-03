import os

ENTRY_TEXT = "I spent my last 1% sending your unsent drafts to Maya — she deserved to read them before you did."

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT + "\n")

if __name__ == "__main__":
    main()
