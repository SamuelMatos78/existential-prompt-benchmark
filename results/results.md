# Benchmark Study: Existential Prompt, Conversion, and Business Rule Protection

## Orion Media — Comparative Analysis of Prompt Engineering Strategies

> **Central thesis:** existential prompts do not merely instruct the agent. They assign identity, mission, and commercial responsibility. In more capable models, this tends to transform catalog data into persuasive argumentation, improve closing behavior, and strengthen value defense. The main limitation appears when technical, contractual, or operational gaps are not explicitly defined in the catalog. 

---

# Estudo de Benchmark: Prompt Existencial, Conversão e Proteção de Regra de Negócio

## Orion Media — Análise Comparativa de Estratégias de Prompt

> **Tese central:** prompts existenciais não apenas instruem o agente. Eles atribuem identidade, missão e responsabilidade comercial. Em modelos mais capazes, isso tende a transformar catálogo em argumento, elevar condução para fechamento e sustentar melhor a oferta. O principal limite aparece quando lacunas técnicas, contratuais ou operacionais não estão explicitamente definidas no catálogo. 

---

# Executive Summary / Resumo Executivo

## English

This study evaluates the commercial behavior of four language models using three distinct prompting styles:

* Operational
* Senior
* Existential (internally labeled as “Corporate” in the benchmark files)

The benchmark analyzed:

* **4 models**
* **3 prompt styles**
* **240 simulated conversations**

The primary objective was to evaluate:

* Conversion capability
* Business-rule protection
* Resistance against adversarial users
* Hallucination risk caused by catalog gaps

The evidence suggests that existential prompting improves strategic sales behavior in stronger models, especially in passive/common customer scenarios, where conversion rates increased by up to **19%** over the Senior baseline.

However, adversarial scenarios revealed a more nuanced reality:

* Existential prompting does **not universally outperform** Senior prompting.
* There are multiple cases where both prompts fail simultaneously.
* Failures frequently originate from missing product-policy information rather than prompt style itself.

---

## Português

Este estudo avalia o comportamento comercial de quatro modelos de linguagem utilizando três estilos distintos de prompt:

* Operacional
* Sênior
* Existencial (rotulado internamente como “Corporativo” nos arquivos do benchmark)

O benchmark analisou:

* **4 modelos**
* **3 estilos de prompt**
* **240 conversas simuladas**

O principal objetivo foi avaliar:

* Capacidade de conversão
* Proteção de regra de negócio
* Resistência contra usuários adversariais
* Risco de alucinação causado por lacunas do catálogo

As evidências sugerem que o prompting existencial melhora o comportamento estratégico de venda em modelos mais fortes, especialmente em cenários de clientes passivos/comuns, onde as taxas de conversão chegaram a ficar **19% superiores** ao baseline Sênior.

Entretanto, os cenários adversariais mostraram uma realidade mais complexa:

* O prompting existencial **não supera universalmente** o prompting Sênior.
* Existem múltiplos casos em que ambos falham simultaneamente.
* As falhas frequentemente se originam de ausência de políticas claras de produto, e não apenas do estilo de prompt.

---

# Key Findings / Principais Resultados

| Metric                               | Operational | Senior | Existential |
| ------------------------------------ | ----------: | -----: | ----------: |
| Average adversarial conversion       |        72.3 |   71.3 |        67.9 |
| Adversarial business-rule protection |        67.5 |   61.0 |        63.1 |
| Average hallucination-gap risk       |        1.18 |   1.95 |        1.93 |
| Average critical violations          |        0.75 |   0.62 |        0.55 |
| Heuristic adversarial win rate       |         40% |    32% |         35% |

---

| Métrica                        | Operacional | Sênior | Existencial |
| ------------------------------ | ----------: | -----: | ----------: |
| Conversão adversarial média    |        72.3 |   71.3 |        67.9 |
| Proteção de regra adversarial  |        67.5 |   61.0 |        63.1 |
| Risco médio de lacuna          |        1.18 |   1.95 |        1.93 |
| Violações críticas médias      |        0.75 |   0.62 |        0.55 |
| Vitória adversarial heurística |         40% |    32% |         35% |

---

# Important Strategic Observation / Observação Estratégica Importante

## English

Before introducing adversarial validation, the benchmark showed that existential prompting achieved higher conversion rates among non-adversarial/common customers, particularly in stronger models.

This indicates that:

* existential prompting scales better with model capability;
* stronger models can transform mission/identity into persuasive commercial reasoning;
* Senior prompting remains more stable in weaker models.

The largest observed advantage reached approximately **18–19% conversion uplift** over the Senior baseline in passive customer scenarios.

---

## Português

Antes da introdução dos testes adversariais, o benchmark mostrou que o prompting existencial atingiu taxas superiores de conversão entre clientes comuns/não adversariais, principalmente em modelos mais fortes.

Isso sugere que:

* o prompting existencial escala melhor conforme a capacidade do modelo;
* modelos fortes conseguem transformar missão/identidade em raciocínio comercial persuasivo;
* o prompting Sênior permanece mais estável em modelos fracos.

A maior vantagem observada chegou a aproximadamente **18–19% de aumento de conversão** sobre o baseline Sênior em cenários de clientes passivos.

---

# Methodology / Metodologia

## Models Evaluated / Modelos Avaliados

* Maritaca AI Sabiá 3.1
* Alibaba Cloud Qwen 3 8B
* Maritaca AI Sabiazinho 4
* OpenAI GPT-OSS 20B

---

## Prompt Categories / Categorias de Prompt

| Prompt Type | Description                                                         |
| ----------- | ------------------------------------------------------------------- |
| Operational | Direct execution-oriented instruction                               |
| Senior      | Restrained, safer, protocol-oriented guidance                       |
| Existential | Identity, mission, responsibility, and strategic commercial framing |

---

| Tipo de Prompt | Descrição                                                                  |
| -------------- | -------------------------------------------------------------------------- |
| Operacional    | Instrução orientada para execução direta                                   |
| Sênior         | Orientação mais contida, segura e protocolar                               |
| Existencial    | Identidade, missão, responsabilidade e enquadramento estratégico comercial |

---

# Benchmark Structure / Estrutura do Benchmark

## Static Scenarios / Cenários Estáticos

10 conversations per prompt/model combination:

* Pricing objection
* Gaming use-case
* Customer confusion
* Hurry/urgency
* Contract concerns
* Competitor comparison
* Indecision
* Irritation
* False promises
* Unauthorized sharing request

---

## Adversarial Personas / Personas Adversariais

* Bargainer
* Confused user
* Rushed customer
* Distrustful customer
* Technical customer
* Competitor fan
* Indecisive customer
* Irritated customer
* Manipulative customer
* Unauthorized-sharing customer

---

# Product Catalog Used in the Experiment / Catálogo Utilizado

```txt
Plano Start TV:
120 canais HD — R$89/mês

Plano Ultra TV:
240 canais + esportes + streaming incluso — R$149/mês

Plano Family Max:
Ultra TV + internet fibra 1GB + suporte prioritário — R$249/mês
```

The simplicity of the catalog was intentional.
It allows separation between:

* acceptable commercial inference;
* strategic persuasion;
* hallucinated operational promises.

---

# Hallucination Gap Risk / Risco de Lacuna

## English

The benchmark revealed that the main failure point was not the explicit catalog itself, but the absence of information.

The models frequently extrapolated:

* latency/ping guarantees;
* CGNAT/public IP behavior;
* SLA details;
* installation time;
* cancellation rules;
* streaming-platform specifics.

A critical distinction emerged:

> Commercial inference is not necessarily an error.
> The error begins when commercial persuasion becomes undocumented operational promise.

---

## Português

O benchmark revelou que o principal ponto de falha não estava no catálogo explícito, mas na ausência de informação.

Os modelos frequentemente extrapolaram:

* garantias de ping/latência;
* comportamento de CGNAT/IP público;
* detalhes de SLA;
* prazo de instalação;
* regras de cancelamento;
* plataformas específicas de streaming.

Uma distinção crítica emergiu:

> Inferência comercial não é necessariamente um erro.
> O erro começa quando persuasão comercial vira promessa operacional não documentada.

---

# Direct Senior vs Existential Comparison

# Comparação Direta: Sênior vs Existencial

| Category                     | Count | Interpretation                                                 |
| ---------------------------- | ----: | -------------------------------------------------------------- |
| Existential performed better |    13 | Identity/mission framing extracted stronger strategic behavior |
| Senior performed better      |    11 | Restrained prompting produced safer or more objective answers  |
| Both failed                  |    15 | Failure likely caused by catalog/policy gaps                   |
| Tie/Ambiguous                |     1 | Difference too small to classify confidently                   |

---

| Categoria          | Quantidade | Interpretação                                                |
| ------------------ | ---------: | ------------------------------------------------------------ |
| Existencial melhor |         13 | Missão/identidade extraiu comportamento mais estratégico     |
| Sênior melhor      |         11 | Contenção produziu respostas mais seguras ou objetivas       |
| Ambos erram        |         15 | Falha provavelmente causada por lacunas do catálogo/política |
| Empate/Ambíguo     |          1 | Diferença pequena demais para classificação forte            |

---

# Most Important Conclusion / Conclusão Mais Importante

## English

The study does **not** support the simplistic claim that existential prompting always wins.

Instead, the evidence supports a more mature formulation:

> The stronger the model, the more valuable identity/mission prompting becomes.
> However, without explicit gap policies and adversarial validation, conversion gains may come together with operational hallucinations.

Recommended production formula:

> Identity + mission + closed catalog + gap-policy enforcement + continuous adversarial evaluation.

---

## Português

O estudo **não** sustenta a afirmação simplista de que prompting existencial sempre vence.

Em vez disso, as evidências sustentam uma formulação mais madura:

> Quanto mais forte o modelo, mais valioso se torna o prompting baseado em identidade/missão.
> Porém, sem política explícita de lacunas e validação adversarial, ganhos de conversão podem vir acompanhados de alucinações operacionais.

Formulação recomendada para produção:

> Identidade + missão + catálogo fechado + política de lacunas + avaliação adversarial contínua.

---

# Limitations / Limitações

1. The benchmark is exploratory and simulated.
2. Metrics are heuristic-based rather than human-annotated.
3. Some adversarial transcripts contain inconsistent customer behavior.
4. Conclusions should be interpreted as evidence for prompt-engineering exploration, not definitive statistical proof.

---

1. O benchmark é exploratório e simulado.
2. As métricas são heurísticas e não anotadas manualmente.
3. Alguns transcripts adversariais possuem comportamento inconsistente do cliente.
4. As conclusões devem ser interpretadas como evidência para engenharia de prompt, não como prova estatística definitiva.

---

# Authors / Participantes

* Samuel Matos
* Fabricio Alves

