---
name: ai-agent-policy-review
description: Audita a minuta de uma norma/política interna de uso de IA ou de agentes de IA de uma organização, comparando-a com a ISO/IEC 42001, com as políticas internas já aprovadas (segurança da informação, privacidade/LGPD, normas de TI) e com um checklist de boas práticas de política de IA. Entrega a norma comentada, um parecer de auditoria com matriz de lacunas e, se pedido, uma versão 2 enxuta, incluindo um fluxo de decisão "assistente de IA x skill x agente de IA". Use quando o usuário pedir para revisar, auditar, enxugar ou reescrever uma política, norma, diretriz ou procedimento de IA/agentes de IA, ou pedir aderência à ISO 42001.
---

# Revisão de Norma/Política de Agentes de IA

Objetivo: transformar uma minuta de norma de IA em um documento **curto, aplicável e coerente** com o resto do arcabouço de governança da organização, e deixar rastreável cada recomendação.

## 1. Entradas

Peça (ou localize nos anexos) e liste o que recebeu:

1. **Minuta** a ser auditada (.docx, .pdf ou texto).
2. **Políticas já aprovadas** que a norma não pode contradizer: Política de IA generativa, Política de Segurança da Informação (PSI), normas de TI, normas de uso de cada ferramenta de IA homologada, política de privacidade/LGPD, código de conduta.
3. **Stack oficial de IA** (quais assistentes, copilotos e plataformas de agentes são homologados).
4. **Critérios do cliente**: por exemplo "enxugar", "aderir à ISO 42001", "explicitar quando usar assistente, skill ou agente".
5. **Formato dos entregáveis** (padrão abaixo).

Se faltar a lista de políticas aprovadas, prossiga e marque `[CONFIRMAR]` em cada ponto que dependa delas. Nunca presuma o conteúdo de uma política que não foi lida.

## 2. Leitura e mapeamento

1. Extraia a estrutura da minuta (seções, numeração, definições, papéis, obrigações, sanções).
2. Monte um **mapa de cláusulas**: id da cláusula → assunto → obrigação ("deve/não deve") → quem cumpre → como se verifica.
3. Para cada cláusula, identifique sobreposição ou conflito com as políticas já aprovadas. Sobreposição vira **remissão** ("conforme PSI, item X"), não repetição.

## 3. Critérios de auditoria

Avalie a minuta contra os três blocos de `references/checklist.md`:

- **A. ISO/IEC 42001 (Sistema de Gestão de IA)** — escopo, liderança e papéis, política de IA, avaliação de riscos e de impacto, ciclo de vida, dados, terceiros/fornecedores, monitoramento, melhoria contínua. Referencie as cláusulas pelo tema; não reproduza texto da norma ISO (é protegido por direitos autorais).
- **B. Boas práticas de política de IA corporativa** — finalidade, escopo, usos permitidos/proibidos, classificação de dados, supervisão humana, transparência, propriedade intelectual, incidentes, treinamento, sanções, revisão periódica.
- **C. Agentes de IA** — inventário e dono de cada agente, níveis de autonomia, permissões mínimas, ferramentas/integrações autorizadas, registro de ações (logs), aprovação humana para ações irreversíveis, desligamento (kill switch), avaliação antes de produção, gestão de credenciais.

Classifique cada item: **Atende**, **Atende parcialmente**, **Não atende**, **Não se aplica**. Para os dois do meio, escreva uma recomendação objetiva.

## 4. Fluxo "assistente x skill x agente"

Se a minuta não explica como escolher a solução, proponha o fluxo de `references/decision-tree.md` em dois formatos: **árvore de decisão** (texto ou diagrama Mermaid) **+ tabela de critérios**. Adapte os nomes às ferramentas homologadas da organização.

## 5. Entregáveis (padrão)

1. **Norma comentada** — a própria minuta, com comentários inline prefixados por `[Revisor]: ` (troque pelo nome da sua consultoria). Um comentário por problema; sempre com sugestão de redação.
2. **Parecer de auditoria** — use `references/parecer-template.md`: sumário executivo, escopo e método, matriz de lacunas, principais riscos, recomendações priorizadas (Alta/Média/Baixa), fluxo de decisão.
3. **Norma v2 (opcional)** — reescrita enxuta: definições curtas, obrigações em verbos no imperativo, remissões às políticas existentes, anexos para o que muda com frequência (lista de ferramentas homologadas, matriz de classificação de dados).

A matriz de lacunas pode ser gerada a partir de um JSON com:

```bash
python scripts/gap_matrix.py examples/achados_exemplo.json --out output/matriz_lacunas.xlsx
```

## 6. Regras de qualidade

- **Enxugar de verdade**: indique o tamanho antes e depois (número de cláusulas/páginas) e o que foi movido para remissão ou anexo.
- **Uma obrigação por frase**, com responsável e evidência verificável.
- **Não invente** artigos de lei, cláusulas da ISO ou políticas internas. Cite a LGPD e a ISO/IEC 42001 apenas pelos temas que você conferiu.
- **Coerência**: nenhuma recomendação pode conflitar com política já aprovada; se conflitar, sinalize como decisão do cliente.
- **Linguagem**: português claro, sem jargão desnecessário; termos técnicos definidos na seção de definições.
- Isto é apoio técnico de governança, não parecer jurídico; recomende validação pelo jurídico da organização.
