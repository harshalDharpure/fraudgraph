# FraudGraph

FraudGraph explores how an investigator might move from a transaction alert to the evidence behind it. This first local slice replays synthetic transfers, applies two transparent rules, groups flagged events into cases, and shows account relationships.

> **Status: live research prototype.** Try the [FraudGraph demo](https://fraudgraph-rho.vercel.app/). The rules are illustrative; this is not a trained fraud model or a production AML system. Do not use real customer data.

## Try it

Requires Python 3.10 or newer and no external packages.

```powershell
python app.py
```

Open http://127.0.0.1:8001 and select **Replay synthetic transactions**. Run `python -m unittest -v` for local tests.

## What it does

The replay contains four invented transfers. A transfer is flagged when its amount is at least 50,000 or it is the third transfer from an account within 60 seconds. Each case records the triggered rule. Duplicate transaction IDs are handled idempotently; reusing an ID with different data is rejected. Events must arrive in timestamp order, and state exists in memory only. The public Vercel function performs only the predefined stateless replay; its page and results were checked on 13 December 2026.

```mermaid
flowchart LR
    A[Synthetic transfers] --> B[Validate and deduplicate]
    B --> C[Velocity and amount rules]
    C --> D[Investigation cases]
    B --> E[Account relationship graph]
```

## Limitations and next steps

This prototype has no authentication, persistence, streaming broker, trained model, production security, or benchmark evidence. Replay resets its in-memory state. The local server binds to localhost; the limited public function accepts no arbitrary transactions. Next work includes durable event ingestion, an investigator workflow, a synthetic labelled dataset, evaluated models, access controls, and measured performance.

<!-- ecosystem-links:start -->
## Explore the ecosystem

[Live portfolio](https://enterprise-ai-portfolio.vercel.app/) · [GitHub profile](https://github.com/harshalDharpure)

The portfolio is live. Individual project repositories may be prototypes or plans; consult each README for its actual status.

### Projects

- [BankOS AI](https://github.com/harshalDharpure/bankos-ai)
- [CreditMind](https://github.com/harshalDharpure/creditmind)
- [FraudGraph](https://github.com/harshalDharpure/fraudgraph)
- [DocuTrust](https://github.com/harshalDharpure/docutrust)
- [OmniBank](https://github.com/harshalDharpure/omnibank)
- [CoreBank Nexus](https://github.com/harshalDharpure/corebank-nexus)
- [InferOS](https://github.com/harshalDharpure/inferos)
- [ModelForge](https://github.com/harshalDharpure/modelforge)
- [EvalOps](https://github.com/harshalDharpure/evalops)
- [SentinelAI](https://github.com/harshalDharpure/sentinel-ai)
- [SecureShip AI](https://github.com/harshalDharpure/secureship-ai)
- [QualityGrid](https://github.com/harshalDharpure/qualitygrid)
- [HealthGuard AI](https://github.com/harshalDharpure/healthguard-ai)
- [FactoryBrain](https://github.com/harshalDharpure/factorybrain)
- [EnterpriseMind](https://github.com/harshalDharpure/enterprisemind)

### Shared repositories

- [Portfolio site source](https://github.com/harshalDharpure/enterprise-ai-portfolio)
- [Shared infrastructure](https://github.com/harshalDharpure/enterprise-ai-infrastructure)
- [Shared SDK](https://github.com/harshalDharpure/enterprise-ai-shared-sdk)
- [GitOps](https://github.com/harshalDharpure/enterprise-ai-gitops)
- [Documentation](https://github.com/harshalDharpure/enterprise-ai-docs)

<!-- ecosystem-links:end -->
