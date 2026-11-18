# Requisitos funcionais e não funcionais

> Identificadores e critérios verificáveis

## Requisitos funcionais

| ID | Requisito | Critério de aceite resumido |
| --- | --- | --- |
| RF-001 | Autenticar contas ativas | Ativa e credencial válida cria sessão; inválida/bloqueada é recusada e auditada |
| RF-002 | Administrar contas | Administrador autorizado cria/edita/ativa/bloqueia; operação sem permissão é negada |
| RF-003 | Administrar papéis e permissões | Mudanças passam a valer nas novas decisões de autorização |
| RF-004 | Manter perfil profissional e áreas | Perfil ligado a conta; registro profissional validado conforme regra definida |
| RF-005 | Cadastrar cliente | Cadastro administrativo acessível só a ator autorizado |
| RF-006 | Manter vínculos | Vínculo guarda período/status; vínculo encerrado deixa de autorizar novo acesso |
| RF-007 | Gerenciar disponibilidade | Intervalo inválido ou sobreposto é recusado |
| RF-008 | Gerenciar agendamento | Criar, confirmar, remarcar e cancelar conforme estado e sem conflito |
| RF-009 | Consultar agenda própria | Psicólogo consulta compromissos de sua atuação autorizada |
| RF-010 | Registrar resultado mínimo | Atendimento registra realizado/não realizado e horários, sem narrativa clínica |
| RF-011 | Consultar auditoria | Administrador com permissão consulta eventos relevantes |
| RF-012 | Gerenciar lista de espera | Vaga compatível gera oferta; confirmação revalida conflito antes da reserva |

## Requisitos não funcionais

| ID | Qualidade requerida | Evidência/aceite |
| --- | --- | --- |
| RNF-001 | Segurança | Cada operação verifica papel e contexto; negação padrão |
| RNF-002 | Proteção de dados | Exposição limitada ao mínimo necessário; segredo não retornável |
| RNF-003 | Auditabilidade | Evento crítico identifica ator, instante, ação, alvo, resultado |
| RNF-004 | Manutenibilidade | Responsabilidade por classe/pacote clara e rastreabilidade mantida |
| RNF-005 | Interação | Conflito, erro e confirmação são comunicados antes de concluir |
| RNF-006 | Confiabilidade | Transição inválida recusada; falha externa não muda reserva |
| RNF-007 | Flexibilidade | Novas áreas configuráveis sem subclassificação artificial |

## Limites de mensuração

O enunciado exige características e critérios mensuráveis, mas não fornece carga, SLA ou ambiente. Definir limiares numéricos com stakeholders antes de declarar tempos máximos ou disponibilidade; os aceites estruturais acima podem ser verificados no modelo e nos cenários.
