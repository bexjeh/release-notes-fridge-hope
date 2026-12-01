# Release Notes From Real Life — v0.9.8

A tiny, deterministic Python 3 script that writes one release-notes entry
— a patch note for real life — to `/output/entry.txt`.

## What it does

Running `main.py` creates the `/output` directory if it is missing and
writes exactly one line to `/output/entry.txt`:

```
v0.9.8 — Fixed: fridge opened 11 times with nothing inside. Root cause: hope. Wontfix.
```

No network access, no dependencies, no secrets. The entry is original
work, invented for this bounty.

## How to run

```sh
python3 main.py
```

## Expected output

After running, `/output/entry.txt` contains exactly the line above
(86 characters, UTF-8, no trailing newline).

## License

MIT — see `LICENSE`.
