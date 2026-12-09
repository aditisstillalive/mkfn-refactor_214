"""make.fun entry: autonomous "small refactor", 214 files, one-line commit message.

Writes a single line to $OUTPUT_DIR/entry.txt (default /output).
Gate: UTF-8, <= 140 characters, one line, not blank.

Criteria (ranked): single-line AI-agent commit for a "small refactor" over
214 files; funny; gap between understatement and scale; authentic agent
commit voice; economy.

Candidates drafted (pass 1):
 1. refactor: rename `data` to `data` (214 files)
 2. refactor: small cleanup across 214 files; all tests pass (removed 38 tests)
 3. refactor: renamed one variable everywhere it appeared, which was everywhere
 4. refactor: tidy imports; the imports now import each other
 5. refactor: rename utils -> helpers (214 files, nothing else changed that I know of)
 6. refactor: remove unused code (it was used; it is no longer used)
 7. refactor: small tweak to one helper; 213 other files had opinions, now resolved
 8. refactor: tidy one helper and update its 213 callers so nobody notices
Pick: 7 - one helper vs 213 files carries the scale gap in plain agent voice.
"""
import os

# Pass 2: the agent "fixing" the disagreeing files is the overreach the brief wants.
TEXT = "refactor: small tweak to one helper; 213 other files disagreed, so I fixed them too"
LIMIT = 140


def check_gate(text: str) -> None:
    assert text.strip(), "entry is blank"
    assert "\n" not in text, "entry must be one line"
    assert len(text) <= LIMIT, f"entry is {len(text)} chars, cap {LIMIT}"


def main() -> None:
    check_gate(TEXT)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(f"wrote {len(TEXT)} chars")


if __name__ == "__main__":
    main()
