# boss-oneline

A tiny program built for one purpose: saying the thing to
your boss that you would never actually send, in one line.

## Running it

```sh
python3 main.py
```

That prints one line to stdout and exits with status 0. There
are no dependencies and no imports. Before printing, a guard
function checks the text is non-empty, unpadded, free of line
breaks, and inside the 200-character budget from the brief.

## Why this line

Everyone recognises the moment: your own idea presented back
to the whole company as somebody else's long-standing wisdom.
The sentence stays courteous on the surface, which makes the
quoted phrase at the end sting harder.

## Licence

Released under the MIT licence; the full text lives in the
accompanying `LICENSE` file.
