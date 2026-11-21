# Proposta de solução

> Plataforma Psicologia Integrada (PPI)

## Decisão

A PPI centraliza administração de contas e permissões, painel geral administrativo, perfis de psicólogos, cadastros de clientes, vínculos profissionais, disponibilidade, agendamentos e histórico operacional mínimo dos atendimentos. A solução reduz a fragmentação descrita no enunciado e explicita quem pode executar cada operação e acessar cada dado.

## Inovação

Lista de espera para horários liberados: preferências de disponibilidade são comparadas com uma vaga; o sistema oferece a oportunidade e exige confirmação humana. Antes de reservar, revalida disponibilidade e conflitos. Não há decisão clínica nem encaixe automático.

## Limites de privacidade

Não modelar prontuário, diagnóstico, notas de sessão ou documentos clínicos. Administrador ou atendente autorizado cria a conta de cargo CLIENTE e o perfil vinculado; não há autocadastro nesta proposta. O cliente só entra depois que a conta existir e estiver ativa. O procedimento seguro de entrega/ativação da credencial inicial precisa ser definido pela organização. Isso não cria canal de contato ou troca de mensagens com o psicólogo, pois o enunciado não define esse canal. O link de lista de espera somente aceita/recusa uma oferta de horário. Atendimento guarda somente resultado operacional (realizado/não realizado) e horários; cancelamento pertence ao estado do agendamento. Histórico é consultável apenas conforme vínculo/regra administrativa e não contém narrativa clínica. Auditoria registra ator, instante, ação, alvo e resultado sem segredos ou narrativa clínica.

## Atores e acesso

Administrador gerencia contas, cadastros e auditoria e consulta o painel geral. O painel apresenta a quantidade de agendamentos no período selecionado, os atendimentos realizados e os agendamentos cancelados em totais agregados, sem nomes, identificadores de clientes ou conteúdo clínico. Psicólogo acessa perfil, agenda e histórico mínimo de clientes com vínculo ativo. Atendente tem acesso restrito a cadastros e não acessa atendimento. Cliente tem conta e perfil próprios, criados por ator autorizado, e consulta somente seus agendamentos após autenticar. Cada Usuario referencia exatamente um Cargo (ADMINISTRADOR, PSICOLOGO, ATENDENTE ou CLIENTE); a aplicação define internamente as operações de cada cargo e verifica vínculo/contexto, sem cadastro Cargo-Permissao. Serviço externo apenas envia avisos operacionais; ele não cria canal de conversa entre cliente e psicólogo.

## Premissas centrais

Cada conta referencia exatamente um Cargo fixo: Administrador, Psicólogo, Atendente ou Cliente. Cargo fica em entidade própria de referência; não existe associação com permissões. Psicólogo e Cliente têm perfis vinculados à conta. As regras de autorização ficam na lógica da aplicação e consideram cargo, operação, titularidade e vínculo profissional ativo. VinculoProfissional é temporal e preserva histórico. Agendamento e Atendimento são entidades distintas. Remarcação encerra o agendamento anterior e cria novo registro ligado a ele; confirmação, cancelamento e estados são modelados separadamente do resultado do atendimento. Sobreposição para psicólogo e cliente é proibida. O enunciado não define horário/fuso, política detalhada de cancelamento, retenção ou duração; esses parâmetros permanecem em aberto para uma implementação futura.

## Por que esta solução

A proposta cobre o escopo mínimo da AV3, reduz coleta e exposição de dados de saúde, cria uma relação temporal que torna autorização verificável e oferece uma inovação pequena que pode ser rastreada entre requisitos, casos de uso, classes, estados, interações e persistência. As premissas e decisões centrais estão resumidas neste documento e detalhadas nos artefatos correspondentes do dossiê.
