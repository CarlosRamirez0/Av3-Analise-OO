# Especificações de casos de uso

> Fluxos, precondições e exceções

## UC-01 — Autenticar usuário

| Elemento | Especificação |
|---|---|
| Objetivo | Autenticar o usuário e iniciar uma sessão válida. |
| Atores | Usuário. |
| Pré-condições | Conta cadastrada. |
| Pós-condições | Sessão válida ou tentativa recusada e auditada. |
| Fluxo principal | Informar credencial; localizar conta; verificar estado e segredo; emitir sessão; registrar tentativa. |
| Alternativas | Credencial inválida; conta bloqueada; serviço indisponível. |
| Exceções e regras | Resposta externa genérica não permite enumeração de contas. |

## UC-02 — Gerenciar contas e atribuir cargo

| Elemento | Especificação |
|---|---|
| Objetivo | Criar e manter contas, cargos e perfis correspondentes. |
| Ator | Administrador. |
| Pré-condições | Sessão ativa e cargo ADMINISTRADOR. |
| Pós-condições | Conta, cargo e perfil correspondente persistidos e auditados. |
| Fluxo principal | Localizar conta ou iniciar cadastro; informar dados mínimos; validar identificador único; definir estado e exatamente um cargo (ADMINISTRADOR, PSICOLOGO, ATENDENTE ou CLIENTE); criar perfil de cliente ou psicólogo quando aplicável; confirmar; persistir alteração e auditoria. |
| Alternativas | Editar, ativar ou bloquear conta existente; administrador autorizado pode alterar cargo, atualizando o perfil correspondente. |
| Exceções | Email duplicado; cargo inválido; perfil incompatível com cargo; tentativa de bloquear a última conta administradora; falha de persistência. |
| Regras | Operações permitidas são definidas pelas regras da aplicação, não por permissões individuais. Nunca mostrar ou registrar senha em texto puro. |

## UC-03 — Manter perfil e áreas de atuação

| Elemento | Especificação |
|---|---|
| Objetivo | Consultar e atualizar perfil profissional e áreas de atuação. |
| Atores | Psicólogo (próprio perfil) ou administrador autorizado. |
| Pré-condições | Usuário existente e sessão ativa. |
| Pós-condições | Perfil profissional atualizado. |
| Fluxo principal | Consultar perfil; editar dados profissionais; associar áreas existentes; validar registro e duplicidade; salvar e auditar. |
| Alternativas | Remover área que não está mais ativa. |
| Exceções | Registro inválido/duplicado; tentativa de editar perfil alheio sem permissão; dado obrigatório ausente. |
| Regra ou premissa em aberto | O enunciado não especifica o formato nem o procedimento de validação do registro profissional. |

## UC-04 — Cadastrar cliente

| Elemento | Especificação |
|---|---|
| Objetivo | Criar perfil de cliente associado a uma conta CLIENTE. |
| Atores | Administrador ou atendente, conforme regra fixa da aplicação. |
| Pré-condições | Sessão ativa e autorização para cadastro. |
| Pós-condições | Perfil CLIENTE criado e associado a uma conta ativa com cargo CLIENTE; após o cadastro, o cliente pode autenticar-se pelo UC-01. |
| Fluxo principal | Administrador ou atendente autorizado informa os campos mínimos da conta e do perfil; sistema valida identificador único e autorização; cria a conta CLIENTE e o perfil associado; registra a credencial de forma segura; persiste os dados e audita a operação. |
| Alternativas | Atualizar perfil existente por ator autorizado. |
| Exceções | Duplicidade; campo inválido; cargo incompatível; falta de autorização. |
| Regras e limites | Cadastro não inclui diagnóstico ou informação clínica. Não há autocadastro nesta proposta: se a conta ainda não existe, o cliente não consegue entrar até que ator autorizado a registre. O método seguro de entregar ou ativar a credencial inicial deve ser definido antes da implementação; a credencial não pode ser revelada em texto puro ao atendente. |

## UC-05 — Manter vínculo profissional-cliente

| Elemento | Especificação |
|---|---|
| Objetivo | Criar ou encerrar vínculo profissional-cliente preservando histórico temporal. |
| Ator | Administrador autorizado. |
| Pré-condições | Cliente e perfil profissional ativos. |
| Pós-condições | Vínculo criado ou encerrado com histórico temporal. |
| Fluxo principal — criar | Selecionar profissional e cliente; validar ambos; definir início; persistir vínculo ativo e auditar. |
| Fluxo principal — encerrar | Informar instante final e motivo administrativo mínimo; mudar estado e auditar. |
| Alternativas | Apresentar vínculo já existente para evitar duplicidade. |
| Exceções | Entidades inativas; datas incoerentes; acesso insuficiente. |
| Regra | Vínculo encerrado não concede novo acesso profissional. |

## UC-06 — Gerenciar disponibilidade

| Elemento | Especificação |
|---|---|
| Objetivo | Criar, alterar ou retirar intervalo de disponibilidade na agenda. |
| Ator | Psicólogo sobre a própria agenda. |
| Pré-condições | Sessão ativa e perfil profissional ativo. |
| Pós-condições | Intervalo disponível ou alterado. |
| Fluxo principal | Informar início/fim; validar fuso, ordem, sobreposição com disponibilidade própria e agendamentos; salvar; auditar. |
| Alternativas | Editar ou retirar intervalo sem reservas incompatíveis. |
| Exceções | Fim anterior ao início; conflito com reserva existente; perfil inativo. |
| Regra ou premissa em aberto | O enunciado não especifica antecedência nem duração padrão para os horários. |

## UC-07 — Gerenciar agendamento

| Elemento | Especificação |
|---|---|
| Objetivo | Criar, confirmar, cancelar ou remarcar agendamento. |
| Atores | Psicólogo sobre a própria agenda; administrador ou atendente nas operações previstas para seu tipo de conta. |
| Pré-condições | Conta ativa; autorização pela regra fixa da aplicação; vínculo profissional ativo quando aplicável. |
| Pós-condições | Estado atualizado e auditado; ao remarcar, registro anterior preservado e novo agendamento ligado a ele. |
| Fluxo principal — criar | Escolher cliente e intervalo; validar disponibilidade e conflitos; persistir como AGENDADO; auditar e solicitar aviso. |
| Fluxo principal — confirmar | Carregar agendamento elegível; revalidar autorização e conflito; transitar a CONFIRMADO. |
| Fluxo principal — cancelar | Validar estado elegível; guardar instante, ator e motivo administrativo mínimo; transitar a CANCELADO; auditar e solicitar aviso. |
| Fluxo principal — remarcar | Preservar cliente e psicólogo; validar novo intervalo e conflitos; encerrar registro anterior como REMARCADO; criar novo agendamento ligado ao anterior, sem sobrescrevê-lo. |
| Exceções | Acesso negado; vínculo encerrado; estado incompatível; intervalo inválido; conflito; falha de persistência. Falha de notificação não reverte mudança persistida. |
| Regras ou premissas em aberto | O enunciado não especifica duração, antecedência nem políticas detalhadas de cancelamento e remarcação; o modelo trata esses valores como configuráveis. |

## UC-08 — Registrar resultado mínimo

| Elemento | Especificação |
|---|---|
| Objetivo | Registrar resultado operacional mínimo do atendimento. |
| Ator | Psicólogo vinculado. |
| Pré-condições | Agendamento confirmado e elegível. |
| Pós-condições | Estado realizado/não realizado e horários guardados. |
| Fluxo principal | Selecionar resultado; validar ator e estado; salvar somente dados mínimos; auditar alteração. |
| Exceções | Atendimento já encerrado; acesso expirado. |
| Regra | O fluxo não inclui campo livre clínico. |

## UC-09 — Consultar auditoria

| Elemento | Especificação |
|---|---|
| Objetivo | Consultar metadados de auditoria dentro do escopo autorizado. |
| Ator | Administrador. |
| Pré-condições | Sessão ativa e tipo de conta autorizado pela regra fixa de auditoria. |
| Pós-condições | Consulta registrada quando classificada sensível. |
| Fluxo principal | Filtrar por período, ator, ação ou alvo; validar escopo; retornar somente metadados necessários. |
| Exceções | Filtro inválido; tipo de conta sem acesso; período fora do limite definido. |
| Regra | Consulta não revela senha, token ou narrativa clínica. |

## UC-10 — Responder à oferta da lista de espera

| Elemento | Especificação |
|---|---|
| Objetivo | Permitir resposta a uma oferta pontual de horário, com confirmação humana. |
| Atores | Atendente autorizado (registra preferência em nome do cliente); cliente/candidato (aceita ou recusa oferta por link de uso único); serviço de notificação. |
| Pré-condições | Cliente ativo e preferência registrada. |
| Fluxo principal | Registrar preferência; ao surgir horário, buscar entradas compatíveis; criar oferta com prazo e token aleatório de escopo único; guardar somente hash do token; notificar; cliente abre link; sistema verifica hash, validade, escopo e estado não utilizado; cliente aceita ou recusa; em caso de aceite, revalidar concorrência e conflitos, criar agendamento e invalidar token. |
| Alternativas | Recusa, expiração, vaga ocupada, link inválido/reutilizado ou falha de notificação: não criar reserva. |
| Exceções e regras | Token não concede acesso a perfil, agenda ou histórico, nem permite mensagens ao psicólogo. A proposta não oferece comunicação direta entre cliente e profissional. |
| Requisito de implementação futura | A gravação da conversão deve ser atômica. |

## UC-11 — Consultar painel geral

| Elemento | Especificação |
|---|---|
| Objetivo | Apresentar totais administrativos agregados de agenda e realização de atendimentos. |
| Ator | Administrador. |
| Pré-condições | Sessão ativa e tipo de conta autorizado pela regra fixa do painel. |
| Pós-condições | Visão resumida apresentada sem alteração de registros. |
| Fluxo principal | Administrador seleciona o período; sistema valida tipo e escopo de acesso; calcula e exibe três totais agregados: registros de agendamento com início marcado no período, independentemente do estado; atendimentos com resultado REALIZADO associados a esses agendamentos; e agendamentos em estado CANCELADO cujo início marcado está no período. |
| Regras | O período é aplicado à data/hora marcada para início do agendamento, inclusive para atendimentos realizados e agendamentos cancelados. Cancelamento é estado do agendamento, não resultado do atendimento. Não exibe nomes, identificadores de clientes ou conteúdo clínico. |
| Exceções | Acesso negado; indisponibilidade parcial. |

## UC-12 — Consultar histórico mínimo de atendimentos

| Elemento | Especificação |
|---|---|
| Objetivo | Consultar histórico operacional mínimo de atendimentos autorizados. |
| Atores | Psicólogo com vínculo ativo com o cliente; administrador somente quando regra administrativa fixa e finalidade definida permitirem. |
| Pré-condições | Sessão ativa e autorização por tipo de conta e contexto. |
| Fluxo principal | Selecionar cliente; validar vínculo ou regra administrativa; listar datas, situação e resultado operacional mínimo do atendimento associado a agendamento; auditar consulta sensível quando aplicável. |
| Exceções | Vínculo encerrado; tipo/contexto não autorizado; ausência de registros. |
| Regras | Não retornar conteúdo clínico. Atendente não pode executar este caso. |

## UC-13 — Consultar próprios agendamentos

| Elemento | Especificação |
|---|---|
| Objetivo | Consultar somente os agendamentos do próprio cliente, sem alterar estados. |
| Ator | Cliente autenticado (cargo CLIENTE). |
| Pré-condições | Conta ativa e perfil de cliente associado. |
| Pós-condições | Lista somente de agendamentos vinculados ao próprio perfil, sem alteração de estado. |
| Fluxo principal | Autenticar; solicitar agenda pessoal; filtrar agendamentos pelo perfil ligado à sessão; exibir data, horário, situação e psicólogo responsável, nos limites dos dados necessários. |
| Exceções | Sessão inválida; perfil ausente; falha de consulta. |
| Regras | Tentativa de informar outro cliente é ignorada ou recusada. Cliente não consulta registro mínimo de atendimento e não pode confirmar, cancelar ou remarcar nesta consulta. |
