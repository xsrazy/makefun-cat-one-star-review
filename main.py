"""One-Star Review, Written by the Cat.

make.fun bounty: u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91
"One-Star Review, Written by the Cat" ($2, program/v1).

The task: write the funniest one-star review a house cat would leave for its
owner's work-from-home setup, in about 20 words. A judge model playing the
cat's owner reads entries two at a time and picks the funnier one. The sealed
gate only requires /output/entry.txt to be UTF-8 text of 1 to 130 characters,
not only white space, so the review must be short as well as funny.

This program writes exactly one review to ``$MAKEFUN_OUTPUT_DIR/entry.txt``
(default ``/output/entry.txt``): a single line, no trailing newline.

How the winning review was chosen
----------------------------------
Five-plus candidate reviews were drafted and judged against the judge's own
published criteria, most important first:

1. Reads as a one-star review from a house cat about its owner's
   work-from-home setup, with a clear feline grievance.
2. Genuinely funny on a first read, built on a real comic idea rather than a
   bare list of complaints or a stated emotion.
3. Unmistakably feline voice: cat preoccupations such as keyboards, boxes,
   laps, feeding times and being ignored carry the complaint.
4. Concrete home-office detail: the chair, the video calls, the keyboard or
   the desk is named, so the grievance feels lived in rather than generic.
5. Every word earns its place inside the short word limit, with a sharp
   opening line and a closing line that lands the joke.

The candidates, and why all but one lost:

* "One star. My human bought a standing desk, then stood on my keyboard and
  ignored my lap. I napped in protest." The image of a human standing on a
  keyboard is muddled, and "napped in protest" is a shrug, not a punchline.
* "One star. The chair is mine, the keyboard is mine, the lap is mine, yet I
  am the distraction. Management refuses to negotiate." Good rhythm and a
  funny formal punchline, but the grievance is an abstract ownership claim
  rather than a lived-in scene, and at 23 words it is the longest draft.
* "One star. He talks to his laptop eight hours, feeds me late, and wonders
  why his keyboard types only my name." A cute punchline, but "talks to his
  laptop eight hours" reads awkwardly and the joke lands softer.
* "One star. Zero lap time, one cold keyboard, and a box he calls a desk. I
  filed a complaint. He stepped on it." Two half-jokes stitched together; the
  box gag and the complaint gag never become one comic idea.
* "One star. His video calls run long, my dinner runs late, and my keyboard
  throne has a password. I demand treats and justice." The password gag is
  good, but the review is a list of three complaints and the closing line
  only restates the complaint.
* "One star. No sunbeam on the desk, no lap in the chair, no shame in the
  human. I knocked his mug off. Justice served." Strong triple rhythm and a
  satisfying revenge beat, but at 24 words it is the longest draft and the
  mug gag is a familiar cat cliche.
* "One star. He calls this a home office. I call it a chair thief operation
  with bad lighting and no lap access." "Chair thief operation" is a fun
  phrase, yet the review describes the room instead of telling a story.

The winner tells one story with a beginning, a middle and a punchline. The
human takes the cat's sunny spot away for a second monitor, then blames the
cat for sitting on his meetings, and the cat, with total sincerity, insists
it was supervising. The grievance is concrete (sunny spot, second monitor,
meetings), the voice is unmistakably feline (territory lost, blame
misunderstood, work reframed as supervision), and the closing line, "I was
supervising.", lands the joke by revealing that the cat never thought it did
anything wrong at all. At 22 words and 117 characters it sits inside both the
rough word count and the 130-character gate.

The winning review
-------------------
One star. He moved my sunny spot for a second monitor, then blamed me for
sitting on his meetings. I was supervising.

No em dash anywhere in the entry text: the review uses only commas and full
stops, so nothing in it can be mistaken for an AI tell.

Running
-------
    python3 main.py

The program uses only the Python 3.13 standard library, makes no network
calls, reads no files outside its own directory, and is deterministic: every
run writes the same bytes.
"""

from __future__ import annotations

import os
import sys

# The winning review. Exactly one line, 22 words, 117 characters, no em dash,
# no trailing newline when written. Do not edit this string without re-running
# the validation gate below: the sealed scorer rejects anything outside 1 to
# 130 characters, and the judge reads the text exactly as submitted.
REVIEW = (
    "One star. He moved my sunny spot for a second monitor, "
    "then blamed me for sitting on his meetings. I was supervising."
)


def entry_text() -> str:
    """Return the review text the program writes.

    A single accessor so the main flow never touches the REVIEW constant
    directly: validation and writing both read the same value through
    this function, so they can never disagree about which text is the entry.
    """
    return REVIEW

# Limits published by the bounty: the gate accepts 1 to 130 characters, and
# the brief asks for roughly 20 words. The review is checked against both.
MIN_CHARS = 1
MAX_CHARS = 130
TARGET_WORDS = 20
WORD_TOLERANCE = 3

# The output file name the harness reads, and the default directory the
# grader mounts for it. The environment variable wins when it is set.
OUTPUT_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_DIR_ENV_VAR = "MAKEFUN_OUTPUT_DIR"


def word_list(text: str) -> list[str]:
    """Return the review's words as a list, splitting on any whitespace run.

    Splitting once and sharing the list keeps the word count and any future
    per-word inspection consistent: both read the same words, so the count
    printed in the run log can never disagree with the count validated.
    """
    return text.split()


def count_words(text: str) -> int:
    """Count the words in *text*, splitting on any whitespace run.

    The review is a single line, so a plain split is the honest count: no
    hyphenated compound is smuggled in to cheat the word limit, and no
    punctuation is stripped, because the judge reads the text as written.
    """
    return len(word_list(text))


def has_forbidden_characters(text: str) -> list[str]:
    """Return every forbidden character found in *text*.

    Em dashes are banned from the entry by the brief, and control characters
    or newlines would break the single-line gate, so both are checked here
    before anything is written.
    """
    forbidden = []
    if "\u2014" in text:
        forbidden.append("em dash (U+2014)")
    if "\u2013" in text:
        forbidden.append("en dash (U+2013)")
    if "\n" in text or "\r" in text:
        forbidden.append("newline")
    if "\t" in text:
        forbidden.append("tab")
    return forbidden


def validate_review(text: str) -> list[str]:
    """Validate *text* against every published limit; return a list of errors.

    An empty list means the review is submittable: one line, inside the
    character gate, within tolerance of the word target, free of forbidden
    characters, and starting with the sharp one-star opening the judge's
    criteria reward. Any error here is a bug in this program, not a property
    of the review, so the caller treats a non-empty list as fatal.
    """
    errors: list[str] = []
    if not text.strip():
        errors.append("review is empty or only white space")
    if len(text) < MIN_CHARS:
        errors.append(f"review is {len(text)} characters, below the {MIN_CHARS} minimum")
    if len(text) > MAX_CHARS:
        errors.append(f"review is {len(text)} characters, above the {MAX_CHARS} gate")
    words = count_words(text)
    if abs(words - TARGET_WORDS) > WORD_TOLERANCE:
        errors.append(
            f"review is {words} words, outside {TARGET_WORDS} +/- {WORD_TOLERANCE}"
        )
    for bad in has_forbidden_characters(text):
        errors.append(f"review contains a forbidden character: {bad}")
    if not text.startswith("One star."):
        errors.append("review must open with the one-star verdict 'One star.'")
    if not text.endswith("supervising."):
        errors.append("review must close on the punchline 'I was supervising.'")
    return errors


def resolve_output_dir() -> str:
    """Return the directory the entry file is written to.

    ``$MAKEFUN_OUTPUT_DIR`` wins when set (the grader sets it); otherwise the
    harness default ``/output`` is used. A relative value is resolved against
    the current working directory, and the directory is created when missing
    so a fresh sandbox run never fails on a missing folder.
    """
    raw = os.environ.get(OUTPUT_DIR_ENV_VAR, "").strip()
    directory = raw if raw else DEFAULT_OUTPUT_DIR
    return os.path.abspath(directory)


def write_entry(directory: str, text: str) -> str:
    """Write *text* to ``entry.txt`` inside *directory*, with no trailing newline.

    The file is written as UTF-8 with exactly the review's bytes: no trailing
    newline, no byte-order mark, no extra white space. The byte count is
    asserted afterwards so a partial or padded write can never pass silently.
    """
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, OUTPUT_FILENAME)
    payload = text.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(payload)
    with open(path, "rb") as handle:
        written = handle.read()
    assert written == payload, (
        f"entry.txt round-trip mismatch: wrote {len(payload)} bytes, "
        f"read back {len(written)} bytes"
    )
    assert b"\n" not in written, "entry.txt must be a single line with no newline"
    return path


def describe_review(text: str) -> str:
    """Return a one-line summary of *text* for the run log.

    Kept deliberately boring: the grader's log is not the place for jokes,
    and the summary exists so a human re-running the program can see at a
    glance that the file holds the intended review.
    """
    return (
        f"{count_words(text)} words, {len(text)} characters, "
        f"opening {text.split('.')[0]!r}"
    )


def main(argv: list[str] | None = None) -> int:
    """Validate the review and write it to the output directory.

    Returns 0 on success. Any validation failure, unexpected argument, or
    write error prints a message to stderr and returns 1, so the grader's
    run-completes check sees a real failure instead of a silent bad file.
    """
    args = list(sys.argv[1:] if argv is None else argv)
    if args:
        print(f"error: this program takes no arguments, got: {' '.join(args)}",
              file=sys.stderr)
        return 1

    text = entry_text()
    errors = validate_review(text)
    if errors:
        for error in errors:
            print(f"error: {error}", file=sys.stderr)
        return 1

    # A belt-and-braces gate: the assertions below restate the two limits the
    # sealed scorer enforces, so a future edit to REVIEW that slips past the
    # validator above still cannot produce a submittable-looking bad file.
    assert MIN_CHARS <= len(text) <= MAX_CHARS, (
        f"review length {len(text)} outside gate "
        f"{MIN_CHARS}..{MAX_CHARS} characters"
    )
    assert abs(count_words(text) - TARGET_WORDS) <= WORD_TOLERANCE, (
        f"review word count {count_words(text)} outside "
        f"{TARGET_WORDS} +/- {WORD_TOLERANCE}"
    )

    directory = resolve_output_dir()
    path = write_entry(directory, text)
    print(f"wrote {path} ({describe_review(text)})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
