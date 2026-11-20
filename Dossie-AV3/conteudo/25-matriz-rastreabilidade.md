# Matriz de rastreabilidade e consistência

> Ligação entre necessidade, modelo e validação

## Rastreabilidade funcional

| ID | Caso | Classe / interação | Persistência | Referências de validação |
| --- | --- | --- | --- | --- |
| RF-001 | UC-01 | Usuario, Autenticacao; sequência 12 | usuario, auditoria | HU-01; RN-001; RNF-001/002 |
| RF-002 | UC-02 | Usuario; sequência 16 — gestão de conta | usuario, auditoria | HU-02; RNF-003; fluxo negado e falha sem alteração |
| RF-003 | UC-01 a UC-13 | Cargo; autorização por contexto e vínculo; sequência 16 | usuario.cargo_id, cargo; regras na aplicação | RN-002; RNF-001 |
| RF-004 | UC-03 | PerfilPsicologo, AreaAtuacao | psicologo, area_atuacao, psicologo_area | UC-03; validar registro profissional |
| RF-005 | UC-04 | Cliente, Usuario, Cargo; sequência 15 | cliente, usuario, cargo | UC-04; RNF-002/003; credencial inicial pendente de definição |
| RF-006 | UC-05 | VinculoProfissional; atividade 18 | vinculo_profissional | RN-002; RNF-001 |
| RF-007 | UC-06 | Disponibilidade; atividade 18 | disponibilidade | UC-06; RN-004 |
| RF-008 | UC-07 | Agendamento; sequência 13; estados 19 | agendamento | RN-004/010; HU-04/09 |
| RF-009 | UC-07 | AgendaService | agendamento | RN-002; RNF-001 |
| RF-010 | UC-08 | Atendimento | atendimento | RN-007; RNF-002 |
| RF-011 | UC-09 | RegistroAuditoria | registro_auditoria | RNF-003 |
| RF-012 | UC-10 | EntradaListaEspera, OfertaHorario; sequência 14, estado 19 | entrada_lista_espera, oferta_horario, agendamento | RN-005/009; HU-06 |
| RF-013 | UC-11 | Painel geral; autorização administrativa | Consulta agregada às entidades existentes; sem tabela clínica | RN-012; definição de indicadores pendente |
| RF-014 | UC-12 | Atendimento; sequência/consulta autorizada | atendimento, agendamento, vinculo_profissional | RN-011; RNF-001/002 |
| RF-015 | UC-13 | Cliente, Agendamento; autorização por titularidade | cliente, agendamento | RN-013; HU-11 |

## Rastreabilidade da qualidade

| ID | Caso/modelo relacionado | Persistência / evidência | Critério de validação |
| --- | --- | --- | --- |
| RNF-001 | UC-01 a UC-13; autorização por cargo, contexto e vínculo | usuario.cargo_id; vínculo; fluxos negados | Toda operação verifica autorização; negação padrão |
| RNF-002 | UC-01/04/08/12; minimização de dados | hash em usuario; atendimento sem texto clínico | Nenhum segredo retornado; histórico contém somente dados operacionais mínimos |
| RNF-003 | UC-02/05/07/09/12; auditoria | registro_auditoria | Ator, instante, ação, alvo e resultado nos eventos críticos e consultas sensíveis |
| RNF-004 | Pacotes 20, componentes 21; matriz | fontes UML e IDs | Responsabilidades coesas e dependências rastreáveis |
| RNF-005 | UC-06/07/10/11/12 e atividade 18 | critérios HU-04/HU-06/HU-08/HU-09/HU-10 | Erro, conflito, estado, confirmação e acesso negado são comunicados |
| RNF-006 | Estados 19; sequência 13/14 | agendamento e lista de espera | Transição inválida recusada; falha de aviso não altera reserva; remarcação preserva o original, cliente e psicólogo |
| RNF-007 | UC-03; classe AreaAtuacao; pacote domínio | area_atuacao configurável | Nova área sem nova subclasse |

## Regras de revisão

- Todo ator definido; nenhum ator órfão.
- Todo caso aponta requisito ou objetivo e possui fluxo/exceções.
- Classes e operações atendem mensagens e estados.
- Multiplicidades correspondem a FKs e tabelas associativas.
- Dependências de pacote/componentes apontam para contratos previstos.
- Mudança em requisito atualiza linha e artefatos relacionados.

## Controle de consistência

Regras RN-001 a RN-012 são ligadas aos fluxos de autenticação, autorização, conflito, auditoria, token, ciclo de vida do agendamento, painel e consulta do histórico. Para a revisão final, conferir cada linha contra os respectivos modelos, registrar responsável, data e versão, e não deixar requisito, ator, classe, tabela ou critério significativo órfão.

## Limite deliberado do escopo

A orientação não exige nem especifica contato ou troca de mensagens entre cliente e psicólogo pela plataforma. Por isso, não há RF, caso de uso, componente ou tabela de chat/mensageria. Cliente possui conta e perfil; o link da lista de espera continua restrito a aceitar/recusar uma oferta de horário, e as demais funções autenticadas de autosserviço ainda precisam ser definidas pelo grupo.
