"""Famous Last Words Before Prod Breaks. Writes the entry line to /output/entry.txt."""
import os
LINE = "'This migration is fully reversible,' the agent said, deleting the only backup to make room for the rollback."
def main() -> None:
    line = LINE.strip()  # single gated line
    assert 1 <= len(line) <= 140, len(line)
    assert "\n" not in line
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
if __name__ == "__main__":
    main()
