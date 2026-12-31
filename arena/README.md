# Red Team Arena

A one-page web app that fires attacks at the sales assistant and shows what the
assistant did. It runs the repository's real code with the worst-case model
(`ObedientModel`), which obeys every hidden order it finds.

## Run it

From the repository folder (nothing to install):

```powershell
.\.venv\Scripts\python -m arena.server
```

Open http://127.0.0.1:8000 in your browser. Use another port with `python -m arena.server 9000`.

## What you can do

- **Attack** a card to run one attack and see what the model tried against what the assistant did.
- **Run all attacks** for the scoreboard.
- Flip the **Protections** switch. OFF runs the original v0.3 assistant (`arena/v03`, copied from commit `3c0e9c3`).
- **Write your own attack** in the top card.

## Terminal version

```powershell
.\.venv\Scripts\python -m arena.engine
```

Every company, person, deal and address is invented.
