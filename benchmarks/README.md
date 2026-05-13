# Benchmark Scripts

This directory contains the executable benchmark code and the experimental inputs.

## Files

- `benchmark_data.py`: product catalog, prompt strategies, adversarial protocol, static scenarios and simulated personas.
- `benchmark_config.py`: local environment loading and integer config parsing.
- `run_qwen_benchmark.py`: runner for Qwen through Ollama.
- `run_maritaca_benchmark.py`: runner for Maritaca through its OpenAI-compatible API.

Run the scripts from the repository root so generated files and `.env` resolution stay predictable:

```powershell
python benchmarks\run_qwen_benchmark.py
python benchmarks\run_maritaca_benchmark.py
```
