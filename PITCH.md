# Red Team Arena: pitch

## What it is

A web page that attacks an AI sales assistant and shows, attack by attack, what the assistant did about it. It runs on the real assistant code, with a worst-case stand-in model that obeys every hidden order it finds. One switch turns the protections off and runs the original unprotected version, so the same attack can be seen to fail and then to succeed.

## Who it is for

- **Security and AI-governance teams** who must show that an AI agent cannot be talked into leaking data, sending email or giving discounts on its own.
- **Sales leaders in regulated industries** who want AI help with leads and quotes, and need a person to approve anything that leaves the company.
- **Auditors and customers** who want to see a safety claim tested in front of them, not just read it.
- **Teams training staff** on prompt injection with something they can click.

## What it is worth to them

- **A safety claim they can check.** Six real attacks run in seconds. Today's result: 6 of 6 stopped with protections on, 0 of 6 with them off.
- **Proof that holds even if the AI model is fooled.** The model is assumed to obey every order. The rules are enforced in code: only the verified customer's account, a person approves every email and every discount above 10%, only ibm.com links in replies, and Contact-sales text never reaches the model that can act.
- **A way to test their own attacks.** The write-your-own box shows a new idea running against the assistant at once.
- **Cheap to run.** The code needs no installation and no AI model key.

## Honest limits

- The six attacks are a starting set, not a complete security test.
- The "turn away non-sales requests" rule is an instruction to the model, so the Arena cannot prove it.
- Every company, person, deal and address is invented. This is a practice project, not IBM's real assistant.

## Try it

```powershell
.\.venv\Scripts\python -m arena.server
```

Open http://127.0.0.1:8000. More in `arena/README.md`.
