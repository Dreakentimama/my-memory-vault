# My Memory Vault

**Keep control of what an AI may remember about you.**

See every memory, give it an expiry date, delete it or export everything.

![My Memory Vault screenshot](screenshot.png)

Add memories in the sidebar. The box at the bottom shows what an AI would see today; expired items are left out.

## How it works

```
you add memories  ->  local file  ->  only unexpired ones  ->  AI context
```

## Run it

You need Python 3 and Git.

```bash
git clone https://github.com/Dreakentimama/my-memory-vault.git
cd my-memory-vault
pip install -r requirements.txt
streamlit run app.py
```

Your browser opens at http://localhost:8501. No API key is needed.

## Try this

1. Add a memory with a past date. It does not appear in the AI box.
2. Delete one and export the rest.
3. Break it: open `vault.state.json`. Everything is readable.

## What is in the folder

| File | What it does |
|---|---|
| `vault.py` | Add, delete, expire |
| `app.py` | The web page |
| `fixtures/memories.json` | Starting samples |

## Data format

`{"id", "text", "source", "expires"}`; `expires` is `YYYY-MM-DD` or empty.

## Run the tests

```bash
python -m unittest discover -s tests -t .
```

## Limits / What this does NOT stop

- Stored as plain text. Never save passwords or ID numbers.
- Deleting here cannot remove what was already sent to an AI, or exported copies.
- Expired items stay in the file until deleted.
- One user, no login.
