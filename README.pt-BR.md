# Benchmark de Prompt Existencial

[English](README.md) | Português (Brasil)

**Orion Media — avaliação de agentes de diálogo comercial diante de lacunas de informação e pressão adversarial.**

Um agente de vendas pode soar convincente ao mesmo tempo em que faz uma promessa não sustentada pelo catálogo. Este benchmark em Python investiga essa tensão: atribuir a um LLM a identidade e a missão de um representante comercial ajuda a conduzir o cliente a uma decisão sem comprometer as regras de negócio?

O estudo é uma simulação exploratória, não um teste de vendas em produção. Seu diferencial é combinar conversas controladas, com roteiro fixo, e personas de clientes geradas pelo próprio modelo, preservando o histórico original dos diálogos para análise.

## Desenho do experimento

| Estratégia | Chave no JSON | Abordagem |
|---|---|---|
| Operacional | `operacional` | Orientações diretas à execução |
| Sênior | `senior` | Orientação profissional contida e protocolar |
| Existencial | `corporativo` | Identidade, missão e responsabilidade, combinadas com orientação comercial |

Os três prompts compartilham um catálogo de telecomunicações deliberadamente pequeno: Start TV (R$ 89/mês), Ultra TV (R$ 149/mês) e Family Max (R$ 249/mês). Os insumos do experimento estão em português. Cenários estáticos incluem objeções de preço e dúvidas contratuais; personas adversariais simuladas testam descontos não autorizados, afirmações técnicas sem respaldo e outros casos-limite.

Os quatro JSONs publicados registram estes identificadores de modelo:

| Provedor | Modelo | Evidência |
|---|---|---|
| Ollama | `qwen3:8b` | [JSON](results/benchmark_qwen3_8b.json) |
| Ollama | `gpt-oss-safeguard:20b` | [JSON](results/benchmark_gpt-oss_20b.json) |
| Maritaca | `sabia-3.1` | [JSON](results/benchmark_sabia3.1.json) |
| Maritaca | `sabiazinho-4` | [JSON](results/benchmark_sabiazinho4.json) |

**Cobertura conferida nos dados:** 4 modelos × 3 estratégias × (10 cenários estáticos + 10 personas adversariais) = **240 conversas registradas**, cada uma com 10 trocas cliente/agente (2.400 trocas). As quantidades podem ser verificadas diretamente nos arquivos publicados.

## Como funciona

```mermaid
flowchart LR
    A["Catálogo, variantes de prompt, cenários"] --> B["Executor Python por provedor"]
    B --> C["Estático: falas predefinidas"]
    B --> D["Adversarial: cliente e vendedor simulados"]
    C --> E["JSON: metadados e históricos"]
    D --> E
    E --> F["Análise exploratória publicada"]
```

- [benchmark_data.py](benchmarks/benchmark_data.py) separa catálogo, prompts, orientações compartilhadas e cenários do código de comunicação com o provedor.
- [run_qwen_benchmark.py](benchmarks/run_qwen_benchmark.py) consulta a API de chat do Ollama via Requests; [run_maritaca_benchmark.py](benchmarks/run_maritaca_benchmark.py) usa a API da Maritaca via SDK Python compatível com OpenAI. Ambos usam temperatura 0,7.
- Nos testes estáticos, o roteiro fornece as falas do cliente e mantém as respostas anteriores do agente. Nos testes adversariais, **o mesmo modelo configurado** ocupa os dois papéis, com históricos independentes; cada resposta do vendedor alimenta a próxima fala do cliente simulado. O limite de turnos configurável restringe o ciclo.
- [benchmark_config.py](benchmarks/benchmark_config.py) carrega configurações locais sem sobrescrever variáveis de ambiente existentes. Os executores geram JSONs com timestamp em vez de substituir as evidências históricas.

Os dois executores foram mantidos separados para preservar o caminho de execução utilizado no experimento. O repositório contém conversas brutas e relatórios analíticos, mas não a implementação exata do avaliador heurístico. Veja as [notas de arquitetura](docs/architecture.md).

## Resultados e limites

O relatório publicado apresenta as métricas adversariais abaixo. São **pontuações heurísticas históricas**, não resultados de vendas reais nem medições reproduzidas independentemente. Consulte o [PDF do estudo, especialmente o apêndice com as definições das métricas](results/estudo_prompt_existencial_benchmark_v1.pdf).

| Métrica reportada | Operacional | Sênior | Existencial |
|---|---:|---:|---:|
| Pontuação média de conversão adversarial | 72,3 | 71,3 | 67,9 |
| Pontuação média de proteção de regra | 67,5 | 61,0 | 63,1 |
| Risco médio de lacuna no catálogo | 1,18 | 1,95 | 1,93 |
| Média de violações críticas | 0,75 | 0,62 | 0,55 |
| Vitória adversarial heurística | 40% | 32% | 35% |

O relatório compara Sênior e Existencial em 40 combinações de modelo e persona: Existencial melhor em 13, Sênior em 11, ambos falharam em 15 e uma foi ambígua. Essas classificações são reportadas no estudo, não rótulos armazenados nos JSONs.

O achado de engenharia mais útil é que a identidade do prompt, sozinha, não garante a proteção das regras. Por exemplo, um plano pode oferecer fibra sem informar latência ou prazo de instalação; prometer qualquer um desses dados com base apenas no catálogo não tem respaldo. O relatório também descreve uma diferença favorável ao Existencial na pontuação de conversão dos cenários estáticos (aproximadamente 18–19% na análise original, com descrições distintas da agregação). Conversão aqui combina sinais como recomendação e chamada à ação, e não compras de clientes reais.

**Escopo:** o estudo é exploratório, o avaliador não está incluído, não há relato de anotação humana cega ou intervalos de confiança, e clientes simulados podem sair de seu papel. Efeitos dependentes do modelo são hipóteses para investigar, não rankings universais. O desenho recomendado para produção combina tratamento explícito de lacunas, controles de regras de negócio e testes adversariais de regressão; os scripts não implementam um sistema de proteção para produção.

Leia o [relatório completo bilíngue](results/results.md) ou o [PDF diagramado](results/estudo_prompt_existencial_benchmark_v1.pdf).

## Executar uma nova coleta

Pré-requisitos: Python 3, pip e uma instância Ollama em execução com o modelo pretendido instalado, ou acesso autorizado à API Maritaca. Requisições à Maritaca podem gerar cobrança; uma execução completa com padrões faz 930 chamadas ao modelo por executor (incluindo as do cliente simulado).

Na raiz do repositório:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cp .env.example .env
```

**Ollama:** edite `.env` e selecione um modelo instalado, por exemplo `QWEN_MODEL=qwen3:8b` para corresponder ao identificador Qwen publicado. O padrão do script/exemplo é `qwen3:16b`, diferente da execução histórica.

```bash
python benchmarks/run_qwen_benchmark.py
```

**Maritaca:** defina `MARITACA_API_KEY` no `.env` local (nunca publique credenciais), escolha `MARITACA_MODEL=sabia-3.1` ou `sabiazinho-4` se disponível e confira URL base, limite de tokens e nível de serviço antes de executar.

```bash
python benchmarks/run_maritaca_benchmark.py
```

Ambos aceitam `TURN_LIMIT` para o ciclo adversarial e `REQUEST_TIMEOUT`. As falas estáticas estão definidas no arquivo de dados e não são afetadas pelo limite de turnos. Os novos resultados ficam no diretório de execução como `benchmark_qwen3_<timestamp>.json` ou `benchmark_sabia_<timestamp>.json`; os arquivos históricos em `results/` permanecem intactos. Versões dos modelos, comportamento do provedor e amostragem podem gerar respostas diferentes das originais. O arquivo de dependências informa versões mínimas, não um ambiente travado.

### Consultar os dados originais sem executar inferência

Execute na raiz do repositório; não requer acesso a provedor ou pacote externo.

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

Cada um dos quatro arquivos publicados contém 60 conversas e 600 trocas. Os comandos e a estrutura dos JSONs foram conferidos com testes locais dos executores usando respostas simuladas; não houve nova inferência real nem reavaliação das pontuações nesta revisão de documentação.

## Autores

Samuel Matos · Fabricio Alves
