# Dicionário de dados e mapeamento ORM

> Classes, tabelas, colunas e restrições

## Mapeamento principal

| Classe/associação | Tabela | Chave e observações |
| --- | --- | --- |
| Cargo | cargo | PK cargo_id; nome UQ; valores fixos: PSICOLOGO, ADMINISTRADOR, ATENDENTE, CLIENTE |
| Usuario | usuario | PK usuario_id; FK cargo_id NOT NULL; nome; email UQ; hash_senha NOT NULL; status NOT NULL |
| PerfilPsicologo | psicologo | PK/FK usuario_id; registro profissional único conforme jurisdição |
| AreaAtuacao | area_atuacao | PK area_id; nome configurável |
| Perfil–Área | psicologo_area | PK composta usuario_id,area_id |
| Cliente | cliente | PK cliente_id; usuario_id UQ/FK NOT NULL; status; perfil da conta de cargo CLIENTE; nome obtido de usuario |
| VinculoProfissional | vinculo_profissional | PK vinculo_id; FK psicologo/cliente; início/fim/status |
| Disponibilidade | disponibilidade | PK; FK psicologo; início < fim |
| Agendamento | agendamento | PK; FK psicologo/cliente; intervalo e estado; FK opcional de autorreferência para remarcação |
| Atendimento | atendimento | PK; FK agendamento UNIQUE; resultado e horários mínimos |
| EntradaListaEspera | entrada_lista_espera | PK; FK cliente; preferência e situação da fila |
| OfertaHorario | oferta_horario | PK oferta_id; FK entrada e psicologo; FK UNIQUE agendamento_id opcional; intervalo/status; hash_token e expira_em NOT NULL |
| RegistroAuditoria | registro_auditoria | PK; FK ator_id para ação humana (nulo apenas para evento automático); instante/ação/alvo/resultado |

## Dicionário de dados — identidade e vínculos

Origem indica o papel ou processo que fornece o valor; sensibilidade é uma classificação operacional proposta para orientar minimização e acesso, não uma categorização jurídica. O enunciado não define canais de contato nem políticas de retenção.

| Tabela.campo | Tipo lógico | Obrigatório | Regra / observação | Origem / sensibilidade |
| --- | --- | --- | --- |
| usuario.usuario_id | UUID | Sim, PK | Identificador interno | Sistema / Identificador interno |
| usuario.nome | VARCHAR(200) | Sim | Nome da pessoa/usuário; também exibido nos perfis Cliente e Psicólogo | Titular ou agente autorizado / Identificação pessoal |
| usuario.email | VARCHAR(254) | Sim, UQ | Login; normalizar caixa/forma segundo política | Titular ou agente autorizado / Identificação pessoal |
| usuario.hash_senha | VARCHAR(255) | Sim | Segredo derivado; nunca retornar em consulta | Sistema a partir de credencial / Credencial crítica |
| usuario.status | ENUM StatusUsuario | Sim | PENDENTE, ATIVO ou BLOQUEADO conforme política | Sistema e administrador / Estado de acesso |
| usuario.cargo_id | UUID | Sim, FK | Cargo único da conta; referencia cargo.cargo_id | Administrador autorizado / Controle de acesso |
| usuario.criado_em | TIMESTAMP TZ | Sim | Auditoria temporal da conta | Sistema / Metadado de conta |
| cargo.cargo_id | UUID | Sim, PK | Identificador interno do cargo | Sistema / Identificador interno |
| cargo.nome | VARCHAR(40) | Sim, UQ | Um dos quatro registros fixos: PSICOLOGO, ADMINISTRADOR, ATENDENTE ou CLIENTE | Catálogo fixo do sistema / Referência de acesso |
| psicologo.usuario_id | UUID | Sim, PK/FK | Perfil 1:0..1 da conta | Sistema / Identificador interno |
| psicologo.registro_profissional | VARCHAR(80) | Sim, UQ* | Unicidade/validação conforme jurisdição confirmada | Psicólogo / Identificação profissional |
| area_atuacao.area_id | UUID | Sim, PK | Identificador interno | Sistema / Identificador interno |
| area_atuacao.nome | VARCHAR(100) | Sim, UQ | Vocabulário configurável | Administrador autorizado / Catálogo profissional |
| psicologo_area.usuario_id / area_id | UUID / UUID | Sim, PK/FK | Associação N:M | Administrador ou psicólogo / Associação profissional |
| cliente.cliente_id | UUID | Sim, PK | Identificador do perfil cliente | Sistema / Identificador interno |
| cliente.usuario_id | UUID | Sim, UQ/FK | Conta correspondente; o usuario.cargo_id deve indicar CLIENTE | Sistema ao criar perfil / Vínculo de conta pessoal |
| cliente.status | ENUM StatusCliente | Sim | Estado cadastral | Ator administrativo autorizado / Estado cadastral |
| vinculo_profissional.vinculo_id | UUID | Sim, PK | Identificador interno | Sistema / Identificador interno |
| vinculo_profissional.psicologo_id / cliente_id | UUID / UUID | Sim, FK | Extremos do vínculo temporal; psicologo_id referencia psicologo.usuario_id | Administrador autorizado / Relação profissional confidencial |
| vinculo_profissional.inicio / fim | TIMESTAMP TZ | início sim; fim não | Fim nulo enquanto ativo; início < fim | Administrador e sistema / Histórico de vínculo restrito |
| vinculo_profissional.status | ENUM EstadoVinculo | Sim | ATIVO ou ENCERRADO | Sistema a partir das transições / Estado de vínculo restrito |

## Dicionário de dados — agenda, inovação e auditoria

| Tabela.campo | Tipo lógico | Obrigatório | Regra / observação | Origem / sensibilidade |
| --- | --- | --- | --- |
| disponibilidade.disponibilidade_id | UUID | Sim, PK | Identificador interno | Sistema / Identificador interno |
| disponibilidade.psicologo_id | UUID | Sim, FK | Referencia psicologo.usuario_id; perfil dono do intervalo | Psicólogo titular / Associação profissional |
| disponibilidade.inicio / fim | TIMESTAMP TZ | Sim | Início < fim; validar sobreposição | Psicólogo titular / Agenda profissional |
| agendamento.agendamento_id | UUID | Sim, PK | Identificador interno | Sistema / Identificador interno |
| agendamento.psicologo_id / cliente_id | UUID | Sim, FK | Participantes da reserva; psicologo_id referencia psicologo.usuario_id | Ator autorizado / Relação de agenda restrita |
| agendamento.inicio / fim | TIMESTAMP TZ | Sim | Início < fim; sem conflito ativo | Ator autorizado / Agenda restrita |
| agendamento.status | ENUM EstadoAgendamento | Sim | AGENDADO, CONFIRMADO, CANCELADO ou REMARCADO; transições conforme máquina de estados | Ator autorizado e sistema / Estado de agenda restrito |
| agendamento.substitui_agendamento_id | UUID | Não, FK UQ | No novo registro de remarcação, referencia o agendamento anterior; deve preservar o mesmo cliente e psicólogo; o registro anterior não é sobrescrito. Regra requer validação do domínio ou chave composta | Sistema ao remarcar / Histórico de agenda restrito |
| atendimento.atendimento_id | UUID | Sim, PK | Identificador interno | Sistema / Identificador interno |
| atendimento.agendamento_id | UUID | Sim, FK UQ | No máximo um atendimento por agendamento | Sistema / Relação operacional restrita |
| atendimento.resultado | ENUM Resultado | Sim | REALIZADO ou NÃO_REALIZADO; sem texto clínico | Psicólogo vinculado / Resultado operacional restrito |
| atendimento.inicio_real / fim_real | TIMESTAMP TZ | Não | Horários efetivos, se conhecidos | Psicólogo vinculado / Registro operacional restrito |
| entrada_lista_espera.entrada_id | UUID | Sim, PK | Identificador interno | Sistema / Identificador interno |
| entrada_lista_espera.cliente_id | UUID | Sim, FK | Perfil cliente associado à conta de cargo CLIENTE | Sistema e atendente autorizado / Relação de agenda restrita |
| entrada_lista_espera.preferencia_inicio / fim | TIMESTAMP TZ | Sim | Janela desejada pelo cliente | Cliente ou atendente autorizado / Preferência de agenda |
| entrada_lista_espera.status | ENUM EstadoListaEspera | Sim | AGUARDANDO, CONCLUIDA ou CANCELADA | Ator autorizado e sistema / Estado de fila |
| registro_auditoria.auditoria_id | UUID | Sim, PK | Identificador interno | Sistema / Identificador interno |
| registro_auditoria.ator_id | UUID | Condicional, FK | Obrigatório para ação humana; nulo somente em evento automático. Desativar usuário em vez de apagar conta preserva o vínculo de auditoria | Sessão ou sistema / Identidade em auditoria restrita |
| registro_auditoria.instante | TIMESTAMP TZ | Sim | Instante da operação | Sistema / Metadado de auditoria restrita |
| registro_auditoria.acao / alvo / resultado | VARCHAR/TEXT | Sim | Metadados mínimos; sem segredo ou narrativa clínica | Sistema e ator da operação / Metadado de auditoria restrita |

## Domínios e nulabilidade

UUID para identificadores; timestamps com fuso definido; status como domínio enumerado controlado; hashes como valor não retornável. Fim do vínculo nulo enquanto ativo. Campo clínico livre é deliberadamente ausente. Os campos cadastrais mínimos de contato e a política de retenção não estão definidos no enunciado; isso não implica um canal de mensagens entre cliente e psicólogo, que não está no escopo atual.

## Integridade e normalização

Cargo é uma entidade de referência com quatro valores fixos; cada usuario referencia exatamente um cargo por FK, sem tabela associativa. Regras de autorização pertencem à lógica da aplicação e combinam cargo, contexto e vínculo profissional quando aplicável; não há catálogo persistido de permissões delegáveis. Cliente e Psicologo são perfis 1:0..1 da conta. Áreas são configuráveis e sua relação N:M permanece associativa. FKs não substituem regras de intervalo temporal. Preferir encerramento/inativação a apagar registros históricos, respeitando política de retenção a definir. Não fixar cascata destrutiva em auditoria.

## Estratégia de herança

Não há herança relacional entre usuário, psicólogo e cliente. Cargo é uma referência 1:N: cada conta possui exatamente um dos quatro cargos fixos e cada cargo pode classificar várias contas. Psicologo e Cliente são perfis 1:0..1 ligados à conta. A autorização é definida por regras na aplicação, sem associação Cargo-Permissao nem acumulação de cargos.

## Dicionário complementar de OfertaHorario

| Tabela.campo | Tipo lógico | Obrigatório | Regra / observação | Origem / sensibilidade |
| --- | --- | --- | --- |
| oferta_horario.oferta_id | UUID | Sim, PK | Identificador de oportunidade individual | Sistema / Identificador interno |
| oferta_horario.entrada_id / psicologo_id | UUID | Sim, FK | Entrada e profissional que oferece a vaga | Sistema por compatibilidade / Relação de agenda restrita |
| oferta_horario.agendamento_id | UUID | Não, FK UNIQUE | Nulo até a conversão; associa cada oferta convertida a no máximo um agendamento | Sistema na conversão / Relação de agenda restrita |
| oferta_horario.inicio / fim | TIMESTAMP TZ | Sim | Intervalo oferecido; início < fim | Disponibilidade profissional via sistema / Horário de oferta restrito |
| oferta_horario.status | ENUM EstadoOferta | Sim | CRIADA, ENVIADA, OFERTADA, ACEITA, CONVERTIDA, EXPIRADA, RECUSADA ou CANCELADA | Cliente e sistema / Estado de oferta restrito |
| oferta_horario.hash_token | VARCHAR(255) | Sim | Hash do token de uso único; sem valor original persistido; a transição para estado terminal impede reutilização, embora o hash possa ser retido para auditoria | Sistema / Verificador secreto |
| oferta_horario.expira_em | TIMESTAMP TZ | Sim | Prazo final para aceitar a oferta | Sistema conforme prazo configurado / Metadado de oferta |
