"""Best One Line of Python: write the entry to /output/entry.txt.

The entry is one line of Python that does a real job: pipe any text into
stdin and it prints the ten most common words as a bar chart, one '#'
per occurrence -- a tiny log/text analyser.

    $ echo "to be or not to be" | python3 -c "<the line>"
    to: ##
    be: ##
    or: #
    not: #
    ...

How it works, left to right: open(0) reads stdin; .split() tokenises it;
collections.Counter counts each word; most_common(10) ranks them; the
f-string draws one '#' per occurrence; '\n'.join stacks the rows.
"""

from pathlib import Path

# The one line, assembled from its three ideas so each stays legible:
#   1. read + count stdin,  2. rank the top 10,  3. draw the bars.
READ_AND_COUNT = "__import__('collections').Counter(open(0).read().split())"
RANK = ".most_common(10)"
DRAW_BARS = "print('\\n'.join(f'{w}: {\"#\"*n}' for w, n in "
ONE_LINER = DRAW_BARS + READ_AND_COUNT + RANK + "))"

# The line must run exactly as written: refuse to ship a broken entry.
compile(ONE_LINER, "<entry>", "exec")
assert 1 <= len(ONE_LINER) <= 500, "entry must be 1-500 characters"

out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(ONE_LINER, encoding="utf-8")
