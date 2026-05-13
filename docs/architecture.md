# Architecture

Este repositório separa código de execução, dados experimentais e resultados publicados. A prioridade é preservar a rastreabilidade do benchmark sem refatorar a lógica usada na coleta dos testes.

## Principles

- Keep the benchmark core stable after collection.
- Make prompts, catalog and scenarios auditable in one place.
- Preserve raw outputs as evidence.
- Document limitations instead of overstating conclusions.
- Treat catalog gaps as first-class risk in prompt engineering.

## Data Flow

```text
benchmark_data.py
  -> prompts, catalog, static scenarios, adversarial personas

run_*_benchmark.py
  -> sends conversations to a model provider
  -> records static and adversarial histories
  -> writes benchmark_*.json outputs

results/*.json
  -> curated raw execution outputs

results/results.md
  -> analytical synthesis and conclusions
```

## Module Boundaries

`benchmarks/benchmark_data.py`

Contains the experimental surface: product catalog, prompt strategies, adversarial protocol, static conversations and simulated customer personas. This file is intentionally explicit because it is part of the research artifact.

`benchmarks/benchmark_config.py`

Loads local environment variables and parses integer configuration values. It does not define benchmark behavior.

`benchmarks/run_qwen_benchmark.py`

Runs the benchmark against a local Ollama-compatible Qwen model.

`benchmarks/run_maritaca_benchmark.py`

Runs the benchmark against Maritaca's OpenAI-compatible API endpoint.

`results/`

Stores the curated evidence of the study: raw JSON runs, the Markdown report and the formatted PDF.

## Why the Code Is Not Heavily Refactored

The benchmark scripts are part of the experimental record. After results are collected, large refactors can make it harder to connect a published conclusion to the exact code path that generated the evidence.

For that reason, the repository uses architectural organization around the scripts instead of rewriting the benchmark engine. Future improvements should be added as new versions, not silent rewrites of the original experiment.

## Production Lesson

The main architectural lesson from the study is that prompt identity is not enough. A production sales agent should combine:

```text
identity framing
closed catalog
explicit gap policy
business-rule guardrails
adversarial regression testing
```

This benchmark isolates that lesson in a small, reproducible domain.
