# Fluxo de escolha: assistente de IA × skill × agente de IA

## Definições curtas

- **Assistente de IA**: conversa sob demanda; a pessoa pede, revisa e decide. Ex.: chat corporativo, copiloto em editor.
- **Skill**: instrução empacotada (procedimento + modelos + scripts) que o assistente segue para uma tarefa recorrente, sempre com a pessoa no controle. Ex.: gerar relatório no padrão da empresa.
- **Agente de IA**: executa uma sequência de passos com ferramentas e integrações, com algum grau de autonomia, por gatilho ou agenda. Ex.: triar chamados e abrir tickets.

## Árvore de decisão

```mermaid
flowchart TD
  A[Nova necessidade de uso de IA] --> B{A tarefa é pontual<br/>ou exploratória?}
  B -- Sim --> AS[Assistente de IA homologado]
  B -- Não, é recorrente --> C{O resultado precisa seguir<br/>um padrão fixo da empresa?}
  C -- Não --> AS
  C -- Sim --> D{Uma pessoa revisa e dispara<br/>cada execução?}
  D -- Sim --> SK[Skill]
  D -- Não --> E{O processo age em sistemas<br/>ou fala com terceiros?}
  E -- Não --> SK
  E -- Sim --> F{Há dono, inventário, logs,<br/>aprovação humana p/ ações<br/>irreversíveis e kill switch?}
  F -- Sim --> AG[Agente de IA]
  F -- Não --> G[Volte para Skill até<br/>cumprir os controles]
```

## Tabela de critérios

| Critério | Assistente | Skill | Agente |
|----------|-----------|-------|--------|
| Frequência | Pontual | Recorrente | Recorrente/contínua |
| Padronização do resultado | Baixa | Alta | Alta |
| Quem dispara | Pessoa | Pessoa | Gatilho, agenda ou pessoa |
| Ação em sistemas | Não | Opcional, com a pessoa | Sim |
| Autonomia | Nenhuma | Baixa | Média a alta (por nível) |
| Aprovação exigida | Uso conforme norma | Dono do processo | Comitê/governança de IA + segurança |
| Controles mínimos | Classificação de dados | + versionamento da skill | + inventário, logs, menor privilégio, kill switch, testes |
| Exemplo | Resumir um documento | Gerar parecer no modelo da casa | Triar e responder e-mails de rotina |
