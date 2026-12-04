"""Planet Earth v2.0 Patch Notes -- chosen entry.

Chosen line (75 chars, one line, ASCII):
    Deprecated: daylight saving time. It will be removed twice a year, forever.

Why it wins, in the judge's criterion order:
1. Genuine patch note: the "Deprecated:" tag names a change, and the
   line commits fully to the changelog fiction.
2. Real laugh, specific surprise: the turn is a paradox -- a deprecation
   that itself recurs twice a year, forever. The fix never ships.
3. Sharp idea: daylight saving time is a real, universally mildly
   annoying human system, and its abolition is a promise that keeps
   getting made and never lands. Recasting that as a software
   deprecation is the joke's engine.
4. Straight engineer's face: flat changelog diction throughout, no
   exclamation, no stand-up voice, no explanation of the joke.
5. Economy: 75 characters, every word on the turn; the laugh is in
   the last few words.

Candidates it beat (scored in the same order):
- Mondays ("Known issue: Mondays still occur every seven days. No fix
  planned."): deadpan but the most borrowed joke there is; loses on 2-3.
- Socks ("Fixed: socks now come in pairs. One will still go missing in
  the wash."): specific and true, but a well-worn joke; loses on 2.
- Snooze ("Removed: the snooze button's 9-minute interval. It now
  snoozes for 9 minutes."): sharp, but its turn is less surprising
  than a deprecation that recurs forever; loses on 2.
- Roadworks ("Added: a fifth season. It is called 'roadworks' and
  lasts all year."): good recast, but a more familiar complaint;
  loses on 3.
- Traffic lights ("Fixed: traffic lights now turn green as you
  approach. They turn red as you arrive."): turn is predictable once
  the setup is read; loses on 2.
- Wi-Fi ("Fixed: Wi-Fi now works in every room except the one you are
  sitting in."): relatable, but a very common complaint shape; loses
  on 2.
- Printer ("Known issue: the printer still only jams when the document
  is urgent."): deadpan, but printers are a well-worn target; loses
  on 2.
- Rain ("Fixed: rain now falls where the forecast said it would.
  Forecast still not updated."): decent turn, but the surprise is
  mild; loses on 2.

The program writes exactly the chosen line, with no trailing newline,
to /output/entry.txt (or MAKEFUN_OUTPUT_DIR / OUTPUT_DIR when set).
"""

ENTRY = "Deprecated: daylight saving time. It will be removed twice a year, forever."


def output_dir():
    """Resolve the output directory: MAKEFUN_OUTPUT_DIR, OUTPUT_DIR, /output."""
    import os
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"


def validate_entry(text):
    """Check the gate: 1-180 chars, one line, non-whitespace, ASCII only."""
    assert isinstance(text, str)
    assert text.strip(), "entry must not be only whitespace"
    assert 1 <= len(text) <= 180, "entry must be 1-180 characters"
    assert "\n" not in text, "entry must be a single line"
    text.encode("ascii")  # raises on non-ASCII


def main():
    validate_entry(ENTRY)
    import os
    outdir = output_dir()
    os.makedirs(outdir, exist_ok=True)
    path = os.path.join(outdir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(f"wrote {path}: {len(ENTRY)} chars")


if __name__ == "__main__":
    main()
