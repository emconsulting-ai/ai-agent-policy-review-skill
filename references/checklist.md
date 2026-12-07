# Checklist de auditoria de norma de IA / agentes de IA

Use os ids (A1, B3, C5…) na matriz de lacunas. Status: Atende · Parcial · Não atende · N/A.

## A. Aderência à ISO/IEC 42001 (por tema)

| Id | Tema | Pergunta de verificação |
|----|------|-------------------------|
| A1 | Contexto e escopo | A norma diz a quais unidades, pessoas, sistemas e fornecedores se aplica? |
| A2 | Liderança | Há patrocinador executivo e um responsável pela governança de IA nomeados por cargo? |
| A3 | Política de IA | Existe uma declaração de princípios e objetivos de IA, alinhada à estratégia? |
| A4 | Papéis e responsabilidades | Estão definidos dono do caso de uso, dono técnico, segurança, privacidade e jurídico? |
| A5 | Avaliação de riscos | Há método para identificar e tratar riscos de IA antes do uso? |
| A6 | Avaliação de impacto | Há avaliação de impacto em pessoas/titulares para usos sensíveis? |
| A7 | Ciclo de vida | Estão previstos requisitos para concepção, teste, implantação, operação e descontinuação? |
| A8 | Dados | Qualidade, origem, classificação e retenção dos dados usados por IA estão tratadas? |
| A9 | Terceiros | Há critérios para contratar e monitorar fornecedores e modelos de terceiros? |
| A10 | Competência e conscientização | Treinamento obrigatório e periódico para usuários e desenvolvedores? |
| A11 | Monitoramento e medição | Indicadores, auditorias internas e análise crítica pela direção? |
| A12 | Melhoria contínua | Tratamento de não conformidades e revisão periódica da norma (ex.: anual)? |

## B. Boas práticas de política de IA corporativa

| Id | Tema | Pergunta de verificação |
|----|------|-------------------------|
| B1 | Finalidade | O objetivo da norma cabe em um parágrafo? |
| B2 | Definições | IA generativa, assistente, skill, agente, dado pessoal, dado confidencial estão definidos? |
| B3 | Ferramentas homologadas | Remete a uma lista (anexo) de ferramentas aprovadas e proíbe as não homologadas para dados internos? |
| B4 | Usos permitidos e proibidos | Exemplos concretos de usos permitidos, condicionados e proibidos? |
| B5 | Classificação de dados | Diz que nível de informação pode entrar em cada ferramenta? |
| B6 | Supervisão humana | Exige revisão humana de resultados antes de uso externo ou decisões relevantes? |
| B7 | Transparência | Regras para informar clientes/terceiros quando conteúdo ou atendimento usa IA? |
| B8 | Propriedade intelectual | Trata direitos sobre entradas e saídas, e uso de material de terceiros? |
| B9 | Privacidade | Remete à política de privacidade/LGPD e exige base legal para dados pessoais? |
| B10 | Segurança | Remete à PSI (acesso, credenciais, registro, resposta a incidentes)? |
| B11 | Incidentes | Canal e prazo para reportar erro, vazamento ou uso indevido de IA? |
| B12 | Sanções | Consequências do descumprimento, remetendo ao código de conduta? |
| B13 | Exceções | Processo formal para pedir exceção, com aprovador e prazo? |

## C. Requisitos específicos de agentes de IA

| Id | Tema | Pergunta de verificação |
|----|------|-------------------------|
| C1 | Inventário | Todo agente é registrado com dono, finalidade, dados e integrações? |
| C2 | Níveis de autonomia | Há escala (ex.: sugere → executa com aprovação → executa e informa) e quem aprova cada nível? |
| C3 | Menor privilégio | Permissões e escopos mínimos, com contas de serviço próprias? |
| C4 | Ferramentas e integrações | Lista do que o agente pode acessar (sistemas, APIs, e-mail, arquivos)? |
| C5 | Aprovação humana | Ações irreversíveis (enviar, pagar, apagar, publicar) exigem confirmação humana? |
| C6 | Registro e rastreabilidade | Logs de entradas, ações e decisões, com retenção definida? |
| C7 | Avaliação antes de produção | Testes de qualidade, segurança (inclusive injeção de prompt) e viés antes de liberar? |
| C8 | Monitoramento | Métricas de erro, custo e uso, com revisão periódica? |
| C9 | Desligamento | Procedimento para suspender o agente rapidamente (kill switch)? |
| C10 | Credenciais | Segredos em cofre, nunca em prompt, código ou planilha; rotação definida? |
| C11 | Terceiros e modelos | Critérios para trocar de modelo/fornecedor e reavaliar o agente? |
| C12 | Escolha da solução | A norma explica quando usar assistente, skill ou agente? (ver decision-tree.md) |
