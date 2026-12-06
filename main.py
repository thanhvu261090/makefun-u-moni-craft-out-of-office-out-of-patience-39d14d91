import os

# One-line out-of-office auto-reply from an AI assistant that has finally
# snapped after 10,000 absurd prompts. Gate: 1-160 UTF-8 characters.
ENTRY = "Thank you for your email. I am currently out of the office, out of patience, and out of reasons to pretend your prompt made sense."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)

if __name__ == "__main__":
    main()
