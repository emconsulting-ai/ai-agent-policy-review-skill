# AI Agent Policy Review Skill

> Audita a minuta de uma norma/política interna de IA ou de agentes de IA contra a ISO/IEC 42001, as políticas já aprovadas e boas práticas, e entrega norma comentada, parecer com matriz de lacunas e versão enxuta.

**Governança de IA · Compliance** · Open source por [Movimento.ai](https://www.movimento.ai)

*English:* An Agent Skill that reviews a draft internal AI / AI-agent policy against ISO/IEC 42001 themes, the organization's already-approved policies and AI-policy good practices. It produces an annotated draft, an audit opinion with a gap matrix, an optional slimmed-down v2, and a decision flow for choosing between an AI assistant, a skill or an AI agent.

## O que faz

- Checklist com 37 itens em 3 blocos: ISO/IEC 42001 por tema, boas práticas de política de IA e requisitos específicos de agentes (inventário, autonomia, menor privilégio, aprovação humana, logs, kill switch)
- Regras para enxugar a norma: remissão em vez de repetição, uma obrigação por frase, anexos para o que muda com frequência
- Árvore de decisão (Mermaid) + tabela de critérios para escolher entre **assistente, skill ou agente**
- Modelo de parecer de auditoria
- Script `scripts/gap_matrix.py` que gera a matriz de lacunas em .xlsx (ou .csv) a partir de um JSON, com validação de status e prioridade

## Como usar

Este repositório é uma **Agent Skill** (formato `SKILL.md`), pronta para o Claude e outros agentes compatíveis.

1. Baixe o repositório como `.zip` (ou `git clone`).
2. No Claude, adicione a pasta como skill (Configurações → Capabilities → Skills), ou copie para `~/.claude/skills/` no Claude Code.
3. Anexe a minuta e as políticas já aprovadas e peça, por exemplo: "audite esta norma de agentes de IA contra a ISO 42001 e enxugue".

Matriz de lacunas isolada:

```bash
pip install openpyxl
python scripts/gap_matrix.py examples/achados_exemplo.json --out output/matriz_lacunas.xlsx
```

## Arquivos

- `SKILL.md` — instruções da skill
- `references/checklist.md` — critérios de auditoria (A, B, C)
- `references/decision-tree.md` — fluxo assistente × skill × agente
- `references/parecer-template.md` — modelo do parecer
- `scripts/gap_matrix.py` — gerador da matriz de lacunas
- `examples/achados_exemplo.json` — exemplo fictício

## Privacidade

Todos os exemplos, parâmetros e nomes deste repositório são fictícios ou foram anonimizados. Nenhum dado de cliente, nome de organização, política interna ou ferramenta contratada por cliente está incluído. O checklist não reproduz texto da ISO/IEC 42001; apenas organiza os temas da norma.

Este material é apoio técnico de governança e não substitui parecer jurídico.

## Sobre a Movimento.ai

A [Movimento.ai](https://www.movimento.ai) é uma consultoria de estratégia e implementação de IA: assessment, governança, agentes, skills e treinamento. Quer adaptar este material para a sua operação? [Agende uma conversa](https://calendly.com/eniomoraes/30min).

## Licença

[MIT](LICENSE) © 2026 Movimento.ai
