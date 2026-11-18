# Matriz de rastreabilidade e consistência

> Ligação entre necessidade, modelo e validação

## Requisitos funcionais

| ID | Caso | Classe / interação | Persistência | Aceite / qualidade |
| --- | --- | --- | --- | --- |
| RF-001 | UC-01 | Usuario, Autenticacao; sequência 12 | usuario, auditoria | Sessão apenas ativa; segurança |
| RF-002 | UC-02 | Usuario; gestão de conta | usuario, auditoria | CRUD autorizado e auditado |
| RF-003 | UC-02 | Papel, Permissao; autorização | usuario_papel, papel_permissao | Atribuição aplicada e negada sem direito |
| RF-004 | UC-03 | PerfilPsicologo, AreaAtuacao | psicologo, area_atuacao, psicologo_area | Perfil e áreas válidos |
| RF-005 | UC-04 | Cliente | cliente | Cadastro mínimo e autorizado |
| RF-006 | UC-05 | VinculoProfissional; atividade 16 | vinculo_profissional | Fim do vínculo revoga acesso novo |
| RF-007 | UC-06 | Disponibilidade; atividade 16 | disponibilidade | Intervalo ordenado e sem conflito |
| RF-008 | UC-07 | Agendamento; sequência 13 | agendamento | Reserva sem sobreposição |
| RF-009 | UC-07 | AgendaService | agendamento | Psicólogo consulta só agenda autorizada |
| RF-010 | UC-08 | Atendimento | atendimento | Resultado mínimo; sem narrativa clínica |
| RF-011 | UC-09 | RegistroAuditoria | registro_auditoria | Metadados críticos consultáveis |
| RF-012 | UC-10 | EntradaListaEspera, OfertaHorario; sequência 14, estado 17 | entrada_lista_espera, oferta_horario, agendamento | Link restrito, expirável e de uso único; revalidar conflito ao converter |

## Requisitos não funcionais

| ID | Caso/modelo relacionado | Persistência / evidência | Critério de validação |
| --- | --- | --- | --- |
| RNF-001 | UC-01 a UC-10; autorização por papel e vínculo | FKs de papel/vínculo; fluxo negado | Toda operação verifica autorização; negação padrão |
| RNF-002 | UC-01/04/08; minimização de dados | hash em usuario; sem texto clínico | Nenhum segredo retornado; atendimento mínimo |
| RNF-003 | UC-02/05/07/09; auditoria | registro_auditoria | Ator, instante, ação, alvo e resultado nos eventos críticos |
| RNF-004 | Pacotes 18, componentes 19; matriz | fontes UML e IDs | Responsabilidades coesas e dependências rastreáveis |
| RNF-005 | UC-06/07/10 e atividade 16 | critérios HU-04/HU-06 | Erro, conflito e confirmação claros antes da conclusão |
| RNF-006 | Estados 17; sequência 13/14 | agendamento e lista de espera | Estado inválido recusado; falha de aviso não altera reserva |
| RNF-007 | UC-03; classe AreaAtuacao; pacote domínio | area_atuacao configurável | Nova área sem nova subclasse |

## Regras de revisão

- Todo ator definido; nenhum ator órfão.
- Todo caso aponta requisito ou objetivo e possui fluxo/exceções.
- Classes e operações atendem mensagens e estados.
- Multiplicidades correspondem a FKs e tabelas associativas.
- Dependências de pacote/componentes apontam para contratos previstos.
- Mudança em requisito atualiza linha e artefatos relacionados.

## Controle de consistência

Regras RN-001 a RN-009 são ligadas aos fluxos de autenticação, autorização, conflito, auditoria, token e estados. Para a revisão final, conferir cada linha contra os respectivos modelos, registrar responsável, data e versão, e não deixar requisito, ator, classe, tabela ou critério significativo órfão.
