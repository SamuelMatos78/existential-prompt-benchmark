# Existential Prompt Benchmark

English | [Português (Brasil)](README.pt-BR.md)

**Orion Media — evaluating commercial dialogue agents under missing information and adversarial pressure.**

A sales assistant can sound convincing while making a promise that the product catalog cannot support. This Python benchmark investigates that tension: does framing an LLM as a representative with an identity and mission help it guide customers toward a decision, without compromising business rules?

The study is an exploratory simulation, not a production sales trial. Its distinctive feature is the combination of controlled, scripted conversations and model-generated customer personas, with the original dialogue histories preserved for inspection.

## Experimental design

| Strategy | Key in JSON | Design |
|---|---|---|
| Operational | `operacional` | Direct task-oriented instructions |
| Senior | `senior` | Restrained, protocol-oriented professional guidance |
| Existential | `corporativo` | Identity, mission and responsibility, combined with commercial guidance |

The three prompts share a deliberately small telecom catalog: Start TV (R$89/month), Ultra TV (R$149/month) and Family Max (R$249/month). The experimental inputs are in Portuguese. Static scenarios include price objections and contractual questions; simulated adversarial personas probe unauthorized discounts, unsupported technical claims and other boundary cases.

The four published JSON files record these exact model identifiers:

| Provider | Model | Evidence |
|---|---|---|
| Ollama | `qwen3:8b` | [JSON](results/benchmark_qwen3_8b.json) |
| Ollama | `gpt-oss-safeguard:20b` | [JSON](results/benchmark_gpt-oss_20b.json) |
| Maritaca | `sabia-3.1` | [JSON](results/benchmark_sabia3.1.json) |
| Maritaca | `sabiazinho-4` | [JSON](results/benchmark_sabiazinho4.json) |

**Verified dataset coverage:** 4 models × 3 strategies × (10 static scenarios + 10 adversarial personas) = **240 recorded conversations**, each with 10 customer/agent exchanges (2,400 exchanges). These counts can be checked directly in the committed artifacts.

## How it works

```mermaid
flowchart LR
    A["Shared catalog, prompt variants, scenarios"] --> B["Provider-specific Python runner"]
    B --> C["Static: scripted customer turns"]
    B --> D["Adversarial: simulated customer and sales agent"]
    C --> E["JSON: run metadata and histories"]
    D --> E
    E --> F["Published exploratory analysis"]
```

- [benchmark_data.py](benchmarks/benchmark_data.py) keeps catalog, prompts, shared response guidance and customer scenarios separate from the transport.
- [run_qwen_benchmark.py](benchmarks/run_qwen_benchmark.py) calls Ollama's chat endpoint via Requests; [run_maritaca_benchmark.py](benchmarks/run_maritaca_benchmark.py) uses Maritaca through the OpenAI-compatible Python SDK. Both use temperature 0.7.
- Static tests deliver predefined turns, retaining the agent's preceding answers. Adversarial tests use the **same configured model** in both roles, with independent histories; each sales reply becomes the simulated customer's next input. The configurable turn limit bounds the loop.
- [benchmark_config.py](benchmarks/benchmark_config.py) loads local environment settings without replacing existing environment variables. Runners save timestamped JSON outputs instead of overwriting historical evidence.

The two runner implementations are kept separate to preserve the code path used in the experiment. The repository contains raw conversations and the analytical reports, but not the exact heuristic scoring implementation. See [architecture notes](docs/architecture.md) for additional context.

## Findings and limitations

The published report records the following adversarial metrics. They are **historical heuristic scores**, not actual sales outcomes or independently reproduced measurements; see the [PDF report, especially the metric definitions in the appendix](results/estudo_prompt_existencial_benchmark_v1.pdf).

| Reported metric | Operational | Senior | Existential |
|---|---:|---:|---:|
| Mean adversarial conversion score | 72.3 | 71.3 | 67.9 |
| Mean business-rule protection score | 67.5 | 61.0 | 63.1 |
| Mean catalog-gap risk | 1.18 | 1.95 | 1.93 |
| Mean critical violations | 0.75 | 0.62 | 0.55 |
| Heuristic adversarial win rate | 40% | 32% | 35% |

The report compares Senior and Existential across 40 model/persona combinations: Existential performed better in 13, Senior in 11, both failed in 15, and one was ambiguous. These comparisons are reported classifications, not labels stored in the JSON.

The most useful engineering finding is that prompt framing alone does not guarantee rule protection. For example, a plan can include fiber service without specifying latency or installation time; promising either from the catalog alone is unsupported. The report also describes a favorable static-scenario conversion-score difference for Existential (roughly 18–19% in the original analysis, with differing descriptions of the aggregation). Conversion here combines signals such as a recommendation and a call to action, not purchases by real customers.

**Scope:** the experiment is exploratory, the scorer is not included, no blinded human annotation or confidence intervals are reported, and simulated customer roles can drift. Model-dependent effects are hypotheses to investigate, not universal rankings. A recommended deployment design combines explicit policies for information gaps, business-rule controls and adversarial regression testing; the scripts themselves do not implement a production guardrail system.

Read the [full bilingual report](results/results.md) or [formatted PDF](results/estudo_prompt_existencial_benchmark_v1.pdf).

## Run a new collection

Prerequisites: Python 3, pip, and either a running Ollama instance with the intended model installed or authorized Maritaca API access. Maritaca requests can incur charges; a full default run makes 930 model calls per runner (including the simulated customer calls).

From the repository root:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cp .env.example .env
```

**Ollama:** edit `.env` and select an installed model, e.g. `QWEN_MODEL=qwen3:8b` to match the published Qwen identifier. Default in the script/example is `qwen3:16b`, not the historical run.

```bash
python benchmarks/run_qwen_benchmark.py
```

**Maritaca:** set `MARITACA_API_KEY` in your local `.env` (never commit credentials), choose `MARITACA_MODEL=sabia-3.1` or `sabiazinho-4` if available, and review base URL, token limit and service tier before running.

```bash
python benchmarks/run_maritaca_benchmark.py
```

Both scripts accept `TURN_LIMIT` for the adversarial loop and `REQUEST_TIMEOUT`. The static turns are defined in the data file and are unaffected by the turn limit. New outputs appear in the working directory as `benchmark_qwen3_<timestamp>.json` or `benchmark_sabia_<timestamp>.json`; the historical files in `results/` are not changed. Model versions, provider behavior and sampling mean a new run need not reproduce the published responses. The requirements file uses minimum versions rather than a locked environment.

### Inspect the original dataset without inference

Run from the repository root; no provider access or third-party package is required.

```python
import json
from pathlib import Path

for path in sorted(Path("results").glob("benchmark_*.json")):
    run = json.loads(path.read_text(encoding="utf-8"))
    conversations = [
        conversation
        for strategy in run["tests"].values()
        for group in ("static", "adversarial")
        for conversation in strategy[group]
    ]
    print(run["metadata"]["model"], len(conversations),
          sum(len(c["history"]) for c in conversations))
```

Each of the four published files has 60 conversations and 600 exchanges. The commands and JSON structure were checked through offline runner tests with mocked model responses; no new live inference or scoring was performed during this documentation review.

## Authors

Samuel Matos · Fabricio Alves
