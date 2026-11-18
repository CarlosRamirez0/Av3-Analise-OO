# Especificações de casos de uso

> Fluxos, precondições e exceções

## UC-01 — Autenticar usuário

Atores: usuário. Pré-condição: conta cadastrada. Pós-condição: sessão válida ou tentativa recusada/auditada. Fluxo: informar credencial; localizar conta; verificar estado e segredo; emitir sessão; registrar tentativa. Alternativas: credencial inválida, conta bloqueada, serviço indisponível. Resposta externa genérica não permite enumeração de contas.

## UC-07 — Criar agendamento

Atores: psicólogo ou ator administrativo autorizado. Pré-condições: identidade válida; permissão; vínculo ativo quando profissional; disponibilidade elegível. Fluxo: escolher cliente/intervalo; autorizar; validar vínculo; validar disponibilidade; verificar conflito profissional e cliente; persistir; auditar; solicitar notificação. Exceções: acesso negado, vínculo encerrado, horário ocupado, intervalo inválido, falha de persistência. Falha da notificação não desfaz reserva; tarefa pode ser repetida sem duplicar efeito.

## UC-08 — Registrar resultado mínimo

Ator: psicólogo vinculado. Pré-condição: agendamento confirmado e elegível. Pós-condição: estado realizado/não realizado e horários guardados. Fluxo: selecionar resultado; validar ator e estado; salvar somente dados mínimos; auditar alteração. Exceções: atendimento já encerrado, acesso expirado. O fluxo não inclui campo livre clínico.

## UC-10 — Converter oferta da lista de espera

Atores: atendente autorizado (registra preferência em nome do cliente), cliente/candidato (responde à oferta por link de uso único) e serviço de notificação. Pré-condições: cliente ativo e preferência registrada. Fluxo: registrar preferência; surgir horário; buscar entradas compatíveis; criar oferta com prazo e token aleatório de escopo único; guardar apenas hash do token; notificar; cliente abre o link; sistema verifica hash, validade, escopo e estado não utilizado; cliente confirma; sistema revalida concorrência e conflitos; cria agendamento e invalida o token. Alternativas: recusa, expiração, vaga ocupada, link inválido/reutilizado ou falha de notificação não criam reserva. O token nunca concede acesso a perfil, agenda ou histórico. A gravação da conversão deve ser atômica na implementação futura.

## UC-02 — Gerenciar contas e papéis

Ator: administrador. Pré-condição: sessão ativa com permissão administrativa. Pós-condição: conta e atribuições persistidas e auditadas. Fluxo: localizar conta ou iniciar cadastro; informar dados mínimos; validar identificador único; definir estado; atribuir papéis permitidos; confirmar; persistir alteração e auditoria. Alternativas: conta existente pode ser editada, ativada ou bloqueada; atribuição pode ser removida. Exceções: email duplicado, permissão insuficiente, última conta administrativa seria bloqueada, falha de persistência. Nunca mostrar ou registrar senha em texto puro.

## UC-03 — Manter perfil e áreas de atuação

Atores: psicólogo (próprio perfil) ou administrador autorizado. Pré-condição: usuário existente e sessão ativa. Pós-condição: perfil profissional atualizado. Fluxo: consultar perfil; editar dados profissionais; associar áreas existentes; validar registro e duplicidade; salvar e auditar. Alternativas: remover área que não está mais ativa. Exceções: registro inválido/duplicado, tentativa de editar perfil alheio sem permissão, dado obrigatório ausente. A política de formato/validação do registro profissional deve ser confirmada.

## UC-04 — Cadastrar cliente

Atores: administrador ou atendente autorizado. Pré-condição: sessão ativa e permissão de cadastro. Pós-condição: registro administrativo criado sem credencial. Fluxo: informar somente campos necessários; pesquisar possível duplicidade; confirmar cadastro; persistir e auditar. Alternativas: registro existente é atualizado por ator autorizado. Exceções: duplicidade, campo inválido, permissão insuficiente. O cadastro não inclui diagnóstico ou informação clínica.

## UC-05 — Manter vínculo profissional-cliente

Ator: administrador autorizado. Pré-condição: cliente e perfil profissional ativos. Pós-condição: vínculo criado ou encerrado com histórico temporal. Fluxo: selecionar profissional e cliente; validar ambos; definir início; persistir vínculo ativo e auditar. Para encerrar, informar instante final e motivo administrativo mínimo, mudar estado e auditar. Alternativas: vínculo já existente é apresentado para evitar duplicidade. Exceções: entidades inativas, datas incoerentes, acesso insuficiente. Vínculo encerrado não concede novo acesso profissional.

## UC-06 — Gerenciar disponibilidade

Ator: psicólogo sobre agenda própria. Pré-condição: sessão ativa e perfil profissional ativo. Pós-condição: intervalo disponível ou alterado. Fluxo: informar início/fim; validar fuso, ordem, sobreposição com disponibilidade própria e agendamentos; salvar; auditar. Alternativas: editar ou retirar intervalo sem reservas incompatíveis. Exceções: fim anterior ao início, conflito com reserva existente, perfil inativo. Política de antecedência e duração é parâmetro pendente.

## UC-09 — Consultar auditoria

Ator: administrador com permissão específica. Pré-condição: sessão ativa e autorização de auditoria. Pós-condição: consulta registrada quando classificada sensível. Fluxo: filtrar por período, ator, ação ou alvo; validar escopo; retornar somente metadados necessários. Exceções: filtro inválido, permissão ausente, período fora do limite definido. A consulta não revela senha, token ou narrativa clínica.
