import os

# The bounty takes one line of 1 to 199 characters (RULES.txt); fail loudly
# in the sandbox instead of handing in a line the gate would refuse.
# The line rewrites the "your session has expired, please log in again"
# notice to be as funny and as painful as possible, landing the joke on
# its final words.
MAX_CHARS = 199

ENTRY = "Your session has expired. Please log in again to retype everything you just lost — it wasn't that good anyway."

def validate(text):
    text = text.strip()
    if not text:
        raise ValueError("entry must not be blank")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} cap")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    return text

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(validate(ENTRY))

if __name__ == "__main__":
    main()
