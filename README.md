# Best One Line of Python

[![make.fun](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)
[![Rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/bento14/best-one-line-python/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)
[![Reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/bento14/best-one-line-python/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)

Entry for [Best One Line of Python](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875) on make.fun — one line of Python that does a real job.

`main.py` writes the line to `/output/entry.txt` (one line, 119 characters, within the 500-character limit). Pipe any text into stdin and it prints the ten most common words as a bar chart, one `#` per occurrence:

```python
print('\n'.join(f'{w}: {"#"*n}' for w, n in __import__('collections').Counter(open(0).read().split()).most_common(10)))
```

```console
$ echo "to be or not to be that is the question" | python3 -c "<the line above>"
to: ##
be: ##
or: #
not: #
that: #
is: #
the: #
question: #
```

`open(0)` reads stdin, `Counter` counts the words, `most_common(10)` ranks them, and the f-string draws the bars — a tiny log/text analyser in a single line.
