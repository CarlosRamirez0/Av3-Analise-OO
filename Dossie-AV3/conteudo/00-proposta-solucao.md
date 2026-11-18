# Proposta de solução

> Plataforma Psicologia Integrada (PPI)

## Decisão

A PPI centraliza administração de contas e permissões, perfis de psicólogos, cadastros administrativos de clientes, vínculos profissionais, disponibilidade, agendamentos e registro operacional mínimo do atendimento. A solução reduz a fragmentação descrita no enunciado e explicita quem pode executar cada operação e acessar cada dado.

## Inovação

Lista de espera para horários liberados: preferências de disponibilidade são comparadas com uma vaga; o sistema oferece a oportunidade e exige confirmação humana. Antes de reservar, revalida disponibilidade e conflitos. Não há decisão clínica nem encaixe automático.

## Limites de privacidade

Não modelar prontuário, diagnóstico, notas de sessão ou documentos clínicos. O cliente é registro administrativo sem conta nesta versão. Atendimento guarda somente resultado operacional e horários. Auditoria registra ator, instante, ação, alvo e resultado sem segredos ou narrativa clínica.

## Atores e acesso

Administrador gerencia contas, papéis, permissões, cadastros e auditoria. Psicólogo acessa perfil, agenda e clientes com vínculo ativo. Atendente é papel opcional e restrito a cadastros; não acessa atendimento. Serviço externo apenas envia avisos.

## Premissas centrais

Uma conta pode ter vários papéis; Psicólogo é perfil ligado a Usuario, não subtipo de autenticação. VinculoProfissional é temporal e preserva histórico. Agendamento e Atendimento são entidades distintas. Sobreposição para psicólogo e cliente é proibida. Horário/fuso, cancelamento, retenção e duração precisam ser confirmados pelo grupo.

## Por que esta solução

A proposta cobre o escopo mínimo da AV3, reduz coleta e exposição de dados de saúde, cria uma relação temporal que torna autorização verificável e oferece uma inovação pequena que pode ser rastreada entre requisitos, casos de uso, classes, estados, interações e persistência. As premissas e decisões centrais estão resumidas neste documento e detalhadas nos artefatos correspondentes do dossiê.
