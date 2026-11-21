# Matriz de rastreabilidade e consistência

> Ligação entre necessidade, modelo e validação

## Rastreabilidade funcional

| ID | Caso | Classe / interação | Persistência | Referências de validação | Teste conceitual |
| --- | --- | --- | --- | --- | --- |
| RF-001 | UC-01 | Usuario, Autenticacao; sequência 12 | usuario, auditoria | HU-01; RN-001; RNF-001/002 | TCF-001 |
| RF-002 | UC-02 | Usuario; sequência 16 — gestão de conta | usuario, auditoria | HU-02; RNF-003; fluxo negado e falha sem alteração | TCF-002 |
| RF-003 | UC-01 a UC-13 | Cargo; autorização por contexto e vínculo; sequência 16 | usuario.cargo_id, cargo; regras na aplicação | RN-002; RNF-001 | TCF-003 |
| RF-004 | UC-03 | PerfilPsicologo, AreaAtuacao | psicologo, area_atuacao, psicologo_area | UC-03; validar registro profissional | TCF-004 |
| RF-005 | UC-04 | Cliente, Usuario, Cargo; sequência 15 | cliente, usuario, cargo | UC-04; RNF-002/003; credencial inicial pendente de definição | TCF-005 |
| RF-006 | UC-05 | VinculoProfissional; atividade 18 | vinculo_profissional | RN-002; RNF-001 | TCF-006 |
| RF-007 | UC-06 | Disponibilidade; atividade 18 | disponibilidade | UC-06; RN-004 | TCF-007 |
| RF-008 | UC-07 | Agendamento; sequência 13; estados 19 | agendamento | RN-004/010; HU-04/09 | TCF-008 |
| RF-009 | UC-07 | AgendaService | agendamento | RN-002; RNF-001 | TCF-009 |
| RF-010 | UC-08 | Atendimento | atendimento | RN-007; RNF-002 | TCF-010 |
| RF-011 | UC-09 | RegistroAuditoria | registro_auditoria | RNF-003 | TCF-011 |
| RF-012 | UC-10 | EntradaListaEspera, OfertaHorario; sequência 14, estado 19 | entrada_lista_espera, oferta_horario, agendamento | RN-005/009; HU-06 | TCF-012 |
| RF-013 | UC-11 | Painel geral; autorização administrativa | Totais agregados por data/hora marcada de início: registros de agendamento, atendimentos realizados associados e agendamentos cancelados; sem identificação de clientes ou dados clínicos | RN-012; HU-08 | TCF-013 |
| RF-014 | UC-12 | Atendimento; sequência/consulta autorizada | atendimento, agendamento, vinculo_profissional | RN-011; RNF-001/002 | TCF-014 |
| RF-015 | UC-13 | Cliente, Agendamento; autorização por titularidade | cliente, agendamento | RN-013; HU-11 | TCF-015 |

## Rastreabilidade da qualidade

| ID | Caso/modelo relacionado | Persistência / evidência | Critério de validação | Teste conceitual |
| --- | --- | --- | --- | --- |
| RNF-001 | UC-01 a UC-13; autorização por cargo, contexto e vínculo | usuario.cargo_id; vínculo; fluxos negados | Toda operação verifica autorização; negação padrão | TCQ-001 |
| RNF-002 | UC-01/04/08/12; minimização de dados | hash em usuario; atendimento sem texto clínico | Nenhum segredo retornado; histórico contém somente dados operacionais mínimos | TCQ-002 |
| RNF-003 | UC-02/05/07/09/12; auditoria | registro_auditoria | Ator, instante, ação, alvo e resultado nos eventos críticos e consultas sensíveis | TCQ-003 |
| RNF-004 | Pacotes 20, componentes 21; matriz | fontes UML e IDs | Responsabilidades coesas e dependências rastreáveis | TCQ-004 |
| RNF-005 | UC-06/07/10/11/12 e atividade 18 | critérios HU-04/HU-06/HU-08/HU-09/HU-10 | Erro, conflito, estado, confirmação e acesso negado são comunicados | TCQ-005 |
| RNF-006 | Estados 19; sequência 13/14 | agendamento e lista de espera | Transição inválida recusada; falha de aviso não altera reserva; remarcação preserva o original, cliente e psicólogo | TCQ-006 |
| RNF-007 | UC-03; classe AreaAtuacao; pacote domínio | area_atuacao configurável | Nova área sem nova subclasse | TCQ-007 |

## Cenários conceituais de validação

Os cenários abaixo são roteiros previstos para inspeção do modelo e para testes futuros; não afirmam execução em software implementado.

| ID | Preparação e ação | Resultado esperado |
| --- | --- | --- |
| TCF-001 | Conta ativa tenta entrar com credencial válida; repetir com credencial inválida e conta bloqueada. | Apenas a tentativa válida cria sessão; as recusas são genéricas e auditadas, sem revelar segredo. |
| TCF-002 | Administrador autorizado cria/edita/bloqueia conta; repetir ação com perfil sem autorização e com email duplicado. | Operação válida persiste e audita; tentativas inválidas são negadas sem alteração indevida. |
| TCF-003 | Percorrer operações de cada cargo com e sem vínculo/contexto exigido. | Cada operação permitida respeita cargo/contexto; acesso sem autorização é negado por padrão. |
| TCF-004 | Administrador atualiza perfil, associa área configurada e submete registro inválido ou duplicado. | Dados válidos são associados; registro inválido/duplicado é recusado conforme a política a confirmar. |
| TCF-005 | Atendente autorizado cadastra conta e perfil CLIENTE; tentar obter a credencial em texto puro. | Conta e perfil ficam ligados e auditados; segredo não é exibido nem registrado em claro. |
| TCF-006 | Criar vínculo, consultar com ele ativo, encerrá-lo e tentar novo acesso profissional. | Histórico do vínculo permanece; novo acesso profissional após encerramento é negado. |
| TCF-007 | Registrar intervalo válido, sobreposto e com fim anterior ao início. | Intervalo válido é aceito; intervalos inválidos/conflitantes são recusados sem reserva. |
| TCF-008 | Criar, confirmar, cancelar e remarcar agendamento, incluindo colisão de horário. | Transições válidas preservam histórico e partes; conflito/transição inválida não cria reserva. |
| TCF-009 | Psicólogo consulta agenda própria e tenta consultar agenda de outro profissional. | Agenda autorizada é retornada; consulta alheia é negada. |
| TCF-010 | Psicólogo vinculado registra resultado e horários; tentar incluir narrativa clínica ou ator sem vínculo. | Apenas dados operacionais mínimos são aceitos; conteúdo clínico e acesso não autorizado são recusados. |
| TCF-011 | Administrador autorizado filtra auditoria; tentar consultar credenciais ou conteúdo clínico. | Apenas metadados necessários são retornados e a consulta sensível é auditada. |
| TCF-012 | Criar preferência, ofertar horário, aceitar oferta válida, expirada e disputar duas confirmações. | Oferta válida revalida vaga e converte uma vez; expirada ou concorrente não cria duplicidade. |
| TCF-013 | Administrador seleciona um período e consulta o painel com registros fictícios. | Apenas administrador autorizado vê os totais de agendamentos com início marcado no período, atendimentos realizados associados e agendamentos cancelados; cliente não é identificado e conteúdo clínico não aparece. |
| TCF-014 | Psicólogo com vínculo ativo, psicólogo sem vínculo, administrador conforme finalidade e atendente consultam histórico. | Acesso segue a regra administrativa e o vínculo; atendente e psicólogo sem vínculo são negados. |
| TCF-015 | Cliente autenticado consulta agenda própria e solicita agenda de outro cliente. | Somente agendamentos próprios são exibidos; não há alteração de estado nem dados de terceiros. |
| TCQ-001 | Aplicar a matriz de permissões a cada operação e contexto modelados. | Nenhuma operação protegida fica sem decisão explícita; caso não permitido é negado. |
| TCQ-002 | Inspecionar dados retornados e persistidos nos fluxos de autenticação, cadastro e atendimento. | Nenhuma senha/token em claro ou narrativa clínica desnecessária aparece nos modelos. |
| TCQ-003 | Inspecionar cada ação/consulta sensível representada. | Ator, instante, ação, alvo e resultado estão previstos sem segredos. |
| TCQ-004 | Conferir cada classe/pacote e cada dependência modelada. | Responsabilidades estão nomeadas e não há dependência direta do domínio a provedor/banco concreto. |
| TCQ-005 | Revisar fluxos de sucesso e recusas de agenda, oferta, autorização e painel. | Erro e próximo estado são identificáveis antes de considerar a operação concluída. |
| TCQ-006 | Percorrer transições válidas/inválidas e falha do serviço de aviso. | Estado inválido é recusado; falha de aviso não desfaz reserva; remarcação mantém vínculo ao original. |
| TCQ-007 | Adicionar uma área de atuação fictícia ao catálogo e revisar o modelo. | Nova área pode ser representada sem criar subclasse de psicólogo. |

## Regras de revisão

- Todo ator definido; nenhum ator órfão.
- Todo caso aponta requisito ou objetivo e possui fluxo/exceções.
- Classes e operações atendem mensagens e estados.
- Multiplicidades correspondem a FKs e tabelas associativas.
- Dependências de pacote/componentes apontam para contratos previstos.
- Mudança em requisito atualiza linha e artefatos relacionados.

## Controle de consistência

Regras RN-001 a RN-013 são ligadas aos fluxos de autenticação, autorização, conflito, auditoria, token, ciclo de vida do agendamento, painel, consulta do histórico e autosserviço do cliente. Para a revisão final, conferir cada linha contra os respectivos modelos, registrar responsável, data e versão, e não deixar requisito, ator, classe, tabela ou critério significativo órfão.

## Limite deliberado do escopo

A orientação não exige nem especifica contato ou troca de mensagens entre cliente e psicólogo pela plataforma. Por isso, não há RF, caso de uso, componente ou tabela de chat/mensageria. Cliente possui conta e perfil; o link da lista de espera continua restrito a aceitar/recusar uma oferta de horário, e as demais funções autenticadas de autosserviço ainda precisam ser definidas pelo grupo.
