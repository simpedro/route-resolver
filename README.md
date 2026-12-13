<!-- SIMPLY ENGINEERED / PROJECT 06 -->
<p align="center"><img src="assets/banner.svg" width="100%" alt="Right signal. Right place. Resolve the most specific route through a clear hierarchy."></p>

# route-resolver

**Python 3.10+ · SYSTEM INTEGRATION · Educational portfolio prototype**

[Simply Engineered](https://github.com/simpedro) · [Source](app.py) · [Tests](test_app.py) · [CI](.github/workflows/tests.yml)

Routes by most-specific active match with explicit ambiguity rejection. Destination IDs are fictional, not credentials or actual webhook URLs.

<p align="center"><img src="assets/flow.svg" width="100%" alt="A matching client and operation rule resolves to the more specific `support-demo` destination."></p>

## How it works

| Stage | Implementation |
| --- | --- |
| **01 · Context** | Client to sub-LOB |
| **02 · Match** | Active routes only |
| **03 · Resolve** | Most specific wins |

## Architecture

<p align="center"><img src="assets/architecture.svg" width="100%" alt="Context → Match → Resolve; In-memory rules · fictional destination IDs"></p>

## Run the demo

Python 3.10 or later; no third-party dependencies.

```bash
git clone https://github.com/simpedro/route-resolver.git
cd route-resolver
python app.py
python -m unittest -v
```

**Expected behavior:** A matching client and operation rule resolves to the more specific `support-demo` destination.

## Repository structure

- `app.py` — Implementation and sample scenario
- `test_app.py` — Regression tests
- `assets/` — Original animated SVG illustrations
- `.github/workflows/` — Continuous integration

## Scope and privacy

An educational portfolio prototype inspired by common operational automation challenges. All examples are fictional and the implementation is newly written; this is not a production system or a copy of employer-owned software. No corporate data, endpoints, credentials, internal names or production source code are included. Visuals illustrate the local sample; they are not live dashboards.

---

<p align="center"><strong>simpedro.</strong> · Made with curiosity. Built with purpose.<br><sub>SIMPLY ENGINEERED / 06</sub></p>
