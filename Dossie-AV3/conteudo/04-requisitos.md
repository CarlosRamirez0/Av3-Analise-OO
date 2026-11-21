# Requisitos funcionais e não funcionais

> Identificadores e critérios verificáveis

## Requisitos funcionais

| ID | Requisito | Critério de aceite resumido |
| --- | --- | --- |
| RF-001 | Autenticar contas ativas | Ativa e credencial válida cria sessão; inválida/bloqueada é recusada e auditada |
| RF-002 | Administrar contas e cargos | Administrador cria/edita/ativa/bloqueia contas e atribui cargo válido; operação é auditada |
| RF-003 | Aplicar autorização por cargo e contexto | A aplicação permite ou nega cada operação conforme cargo da conta, vínculo e contexto; os quatro cargos são fixos e não há delegação individual de permissões |
| RF-004 | Manter perfil profissional e áreas | Perfil ligado a conta; registro profissional validado conforme regra definida |
| RF-005 | Cadastrar cliente e sua conta | Administrador ou atendente autorizado cria perfil associado a uma conta ativa de cargo CLIENTE; o cadastro é auditado; método de entrega/ativação da credencial inicial será definido antes da implementação |
| RF-006 | Manter vínculos | Vínculo guarda período/status; vínculo encerrado deixa de autorizar novo acesso |
| RF-007 | Gerenciar disponibilidade | Intervalo inválido ou sobreposto é recusado |
| RF-008 | Gerenciar agendamento | Criar, confirmar, remarcar e cancelar conforme estado e sem conflito |
| RF-009 | Consultar agenda própria | Psicólogo consulta compromissos de sua atuação autorizada |
| RF-010 | Registrar resultado mínimo | Atendimento registra realizado/não realizado e horários, sem narrativa clínica |
| RF-011 | Consultar auditoria | Administrador consulta eventos relevantes conforme regra fixa da aplicação |
| RF-012 | Gerenciar lista de espera | Vaga compatível gera oferta; confirmação revalida conflito antes da reserva |
| RF-013 | Consultar painel geral | Administrador autorizado consulta totais agregados de registros de agendamento com início marcado no período selecionado, atendimentos realizados ligados a esses registros e agendamentos cancelados nesse período; nenhum cliente é identificado e nenhum conteúdo clínico é exibido |
| RF-014 | Consultar histórico mínimo de atendimentos | Psicólogo com vínculo ativo ou administrador segundo regra administrativa explícita consulta registros operacionais mínimos; atendente não acessa |
| RF-015 | Consultar próprios agendamentos | Cliente autenticado consulta somente seus agendamentos; não altera estado nem vê dados de outros clientes |

## Requisitos não funcionais

| ID | Qualidade requerida | Evidência/aceite |
| --- | --- | --- |
| RNF-001 | Segurança | Cada operação verifica tipo fixo de conta e contexto; negação padrão |
| RNF-002 | Proteção de dados | Exposição limitada ao mínimo necessário; segredo não retornável |
| RNF-003 | Auditabilidade | Evento crítico identifica ator, instante, ação, alvo, resultado |
| RNF-004 | Manutenibilidade | Responsabilidade por classe/pacote clara e rastreabilidade mantida |
| RNF-005 | Interação | Conflito, erro e confirmação são comunicados antes de concluir |
| RNF-006 | Confiabilidade | Transição inválida recusada; falha externa não muda reserva |
| RNF-007 | Flexibilidade | Novas áreas configuráveis sem subclassificação artificial |

## Limites de mensuração

O enunciado exige características e critérios mensuráveis, mas não fornece carga, SLA ou ambiente. Definir limiares numéricos com stakeholders antes de declarar tempos máximos ou disponibilidade; os aceites estruturais acima podem ser verificados no modelo e nos cenários.
