# FraudGraph

FraudGraph explores how an investigator might move from a transaction alert to the evidence behind it. This first local slice replays synthetic transfers, applies two transparent rules, groups flagged events into cases, and shows account relationships.

> **Status: local research prototype.** The rules are illustrative; this is not a trained fraud model, a production AML system, or a live deployment. Do not use real customer data.

## Try it

Requires Python 3.10 or newer and no external packages.

```powershell
python app.py
```

Open http://127.0.0.1:8001 and select **Replay synthetic transactions**. Run `python -m unittest -v` for local tests.

## What it does

The replay contains four invented transfers. A transfer is flagged when its amount is at least 50,000 or it is the third transfer from an account within 60 seconds. Each case records the triggered rule. Duplicate transaction IDs are handled idempotently; reusing an ID with different data is rejected. Events must arrive in timestamp order, and state exists in memory only.

```mermaid
flowchart LR
    A[Synthetic transfers] --> B[Validate and deduplicate]
    B --> C[Velocity and amount rules]
    C --> D[Investigation cases]
    B --> E[Account relationship graph]
```

## Limitations and next steps

This prototype has no authentication, persistence, streaming broker, trained model, production security, or benchmark evidence. Replay resets its in-memory state. It binds to localhost and must not be exposed publicly. Next work includes durable event ingestion, an investigator workflow, a synthetic labelled dataset, evaluated models, access controls, and measured performance.
