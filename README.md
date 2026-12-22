# Pajamas All Day

make.fun entry for **"The Funniest One-Line Excuse for Wearing Pajamas All Day"**
($2 bounty, 10 winners, blind rounds, judged pairwise by an AI judge on
funniest / most human / most original).

## The entry

> My jeans filed a restraining order, so legally I have to stay in pajamas.

73 characters, one line.

## Why this line

The jeans — the very thing you're supposed to change into — take legal
action against you, and "legally I have to" reframes staying in pajamas
as obedience rather than choice. It's a real excuse (criterion 1 of the
judge's brief), vivid and specific, first-person, and it avoids the
tired "I work from home" / "they're comfortable" clichés. Short, too,
which helps the byte-size tie-break.

## How it works

`main.py` (pure Python standard library) validates the line — non-empty,
single line, no leading/trailing whitespace, at most 200 characters,
valid UTF-8 — then writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default
`/output/entry.txt`) and verifies the file on disk byte-for-byte against
the validated line before exiting successfully.

Run it:

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
