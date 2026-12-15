# Local grader-style check — The Honest Excuse

Gate: `/output/entry.txt` must be UTF-8 text of 1–280 characters, not only
white space.

## Method
- Copied the entry to a temp dir, files chmod 444 (read-only), dirs 755.
- Ran twice as user `nobody` from cwd `/` with
  `MAKEFUN_OUTPUT_DIR` pointing at a writable temp output dir:
  `python3 -P -s /tmp/he-test/main.py`
- Compared the two outputs byte for byte.

## Results
- Run 1 exit code: 0
- Run 2 exit code: 0
- entry.txt sha256 (both runs):
  `a4583afaac559278403e3c28ccefe52cb42e383c55d29fc5f34af141619beb78`
- Byte-identical across runs: yes (`cmp` clean)
- Output: 134 bytes, 132 characters including trailing newline,
  131 characters of text — inside the 1–280 gate, valid UTF-8, not blank.

Line written:

> Sorry, I spent the week replying to messages asking how the report was
> going — the progress updates are finished, the report isn't.
