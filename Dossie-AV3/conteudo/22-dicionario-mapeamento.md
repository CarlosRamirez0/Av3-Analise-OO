# Dicionário de dados e mapeamento ORM

> Classes, tabelas, colunas e restrições

## Mapeamento principal

| Classe/associação | Tabela | Chave e observações |
| --- | --- | --- |
| Usuario | usuario | PK usuario_id; email UQ; hash_senha NOT NULL; status NOT NULL |
| Papel | papel | PK papel_id; nome UQ |
| Permissao | permissao | PK permissao_id; codigo UQ |
| Usuario–Papel | usuario_papel | PK composta usuario_id,papel_id; duas FKs |
| Papel–Permissao | papel_permissao | PK composta papel_id,permissao_id |
| PerfilPsicologo | psicologo | PK/FK usuario_id; registro profissional único conforme jurisdição |
| AreaAtuacao | area_atuacao | PK area_id; nome configurável |
| Perfil–Área | psicologo_area | PK composta usuario_id,area_id |
| Cliente | cliente | PK cliente_id; status; sem credencial |
| VinculoProfissional | vinculo_profissional | PK vinculo_id; FK psicologo/cliente; início/fim/status |
| Disponibilidade | disponibilidade | PK; FK psicologo; início < fim |
| Agendamento | agendamento | PK; FK psicologo/cliente; intervalo e estado |
| Atendimento | atendimento | PK; FK agendamento UNIQUE; resultado e horários mínimos |
| EntradaListaEspera | entrada_lista_espera | PK; FK cliente; preferência e situação da fila |
| OfertaHorario | oferta_horario | PK oferta_id; FK entrada e psicologo; FK UNIQUE agendamento_id opcional; intervalo/status; hash_token e expira_em NOT NULL |
| RegistroAuditoria | registro_auditoria | PK; ator opcional para conta removida; instante/ação/alvo/resultado |

## Dicionário de dados — identidade e vínculos

| Tabela.campo | Tipo lógico | Obrigatório | Regra / observação |
| --- | --- | --- | --- |
| usuario.usuario_id | UUID | Sim, PK | Identificador interno |
| usuario.email | VARCHAR(254) | Sim, UQ | Login; normalizar caixa/forma segundo política |
| usuario.hash_senha | VARCHAR(255) | Sim | Segredo derivado; nunca retornar em consulta |
| usuario.status | ENUM StatusUsuario | Sim | PENDENTE, ATIVO ou BLOQUEADO conforme política |
| usuario.criado_em | TIMESTAMP TZ | Sim | Auditoria temporal da conta |
| papel.papel_id | UUID | Sim, PK | Identificador interno |
| papel.codigo | VARCHAR(60) | Sim, UQ | Código estável do papel |
| permissao.permissao_id | UUID | Sim, PK | Identificador interno |
| permissao.codigo | VARCHAR(100) | Sim, UQ | Ação autorizável |
| usuario_papel.usuario_id | UUID | Sim, PK/FK | Referência à conta |
| usuario_papel.papel_id | UUID | Sim, PK/FK | Referência ao papel |
| papel_permissao.papel_id | UUID | Sim, PK/FK | Referência ao papel |
| papel_permissao.permissao_id | UUID | Sim, PK/FK | Referência à permissão |
| psicologo.usuario_id | UUID | Sim, PK/FK | Perfil 1:0..1 da conta |
| psicologo.registro_profissional | VARCHAR(80) | Sim, UQ* | Unicidade/validação conforme jurisdição confirmada |
| area_atuacao.area_id | UUID | Sim, PK | Identificador interno |
| area_atuacao.nome | VARCHAR(100) | Sim, UQ | Vocabulário configurável |
| psicologo_area.usuario_id / area_id | UUID / UUID | Sim, PK/FK | Associação N:M |
| cliente.cliente_id | UUID | Sim, PK | Registro administrativo sem login |
| cliente.nome | VARCHAR(200) | Sim | Dado pessoal; acesso restrito |
| cliente.status | ENUM StatusCliente | Sim | Estado cadastral |
| vinculo_profissional.vinculo_id | UUID | Sim, PK | Identificador interno |
| vinculo_profissional.psicologo_id / cliente_id | UUID / UUID | Sim, FK | Extremos do vínculo temporal |
| vinculo_profissional.inicio / fim | TIMESTAMP TZ | início sim; fim não | Fim nulo enquanto ativo; início < fim |
| vinculo_profissional.status | ENUM EstadoVinculo | Sim | ATIVO ou ENCERRADO |

## Dicionário de dados — agenda, inovação e auditoria

| Tabela.campo | Tipo lógico | Obrigatório | Regra / observação |
| --- | --- | --- | --- |
| disponibilidade.disponibilidade_id | UUID | Sim, PK | Identificador interno |
| disponibilidade.psicologo_id | UUID | Sim, FK | Perfil dono do intervalo |
| disponibilidade.inicio / fim | TIMESTAMP TZ | Sim | Início < fim; validar sobreposição |
| agendamento.agendamento_id | UUID | Sim, PK | Identificador interno |
| agendamento.psicologo_id / cliente_id | UUID | Sim, FK | Participantes da reserva |
| agendamento.inicio / fim | TIMESTAMP TZ | Sim | Início < fim; sem conflito ativo |
| agendamento.status | ENUM EstadoAgenda | Sim | Transições segundo máquina de estados |
| atendimento.atendimento_id | UUID | Sim, PK | Identificador interno |
| atendimento.agendamento_id | UUID | Sim, FK UQ | No máximo um atendimento por agendamento |
| atendimento.resultado | ENUM Resultado | Sim | REALIZADO ou NÃO_REALIZADO; sem texto clínico |
| atendimento.inicio_real / fim_real | TIMESTAMP TZ | Não | Horários efetivos, se conhecidos |
| entrada_lista_espera.entrada_id | UUID | Sim, PK | Identificador interno |
| entrada_lista_espera.cliente_id | UUID | Sim, FK | Pessoa cadastrada; sem conta |
| entrada_lista_espera.preferencia_inicio / fim | TIMESTAMP TZ | Sim | Janela desejada pelo cliente |
| entrada_lista_espera.status | ENUM EstadoListaEspera | Sim | AGUARDANDO, CONCLUIDA ou CANCELADA |
| registro_auditoria.auditoria_id | UUID | Sim, PK | Identificador interno |
| registro_auditoria.ator_id | UUID | Não, FK | Pode ficar nulo para manter evento após desativação |
| registro_auditoria.instante | TIMESTAMP TZ | Sim | Instante da operação |
| registro_auditoria.acao / alvo / resultado | VARCHAR/TEXT | Sim | Metadados mínimos; sem segredo ou narrativa clínica |

## Domínios e nulabilidade

UUID para identificadores; timestamps com fuso definido; status como domínio enumerado controlado; hashes como valor não retornável. Fim do vínculo nulo enquanto ativo. Campo clínico livre é deliberadamente ausente. As colunas exatas de contato e retenção devem ser aprovadas pelo grupo.

## Integridade e normalização

Entidades separadas reduzem repetição; áreas e papéis são tabelas de referência; N:M são associativas. FKs não substituem regras de intervalo temporal. Preferir encerramento/inativação a apagar registros históricos, respeitando política de retenção a definir. Não fixar cascata destrutiva em auditoria.

## Estratégia de herança

Não há herança relacional entre usuário e psicólogo. Psicólogo é perfil 1:0..1 ligado à conta; administrador/atendente são papéis. Esta opção mantém autenticação única e permite múltiplos papéis sem hierarquia artificial.

## Dicionário complementar de OfertaHorario

| Tabela.campo | Tipo lógico | Obrigatório | Regra / observação |
| --- | --- | --- | --- |
| oferta_horario.oferta_id | UUID | Sim, PK | Identificador de oportunidade individual |
| oferta_horario.entrada_id / psicologo_id | UUID | Sim, FK | Entrada e profissional que oferece a vaga |
| oferta_horario.agendamento_id | UUID | Não, FK UNIQUE | Nulo até a conversão; associa cada oferta convertida a no máximo um agendamento |
| oferta_horario.inicio / fim | TIMESTAMP TZ | Sim | Intervalo oferecido; início < fim |
| oferta_horario.status | ENUM EstadoOferta | Sim | CRIADA, ENVIADA, OFERTADA, ACEITA, CONVERTIDA, EXPIRADA, RECUSADA ou CANCELADA |
| oferta_horario.hash_token | VARCHAR(255) | Sim | Hash do token de uso único; sem valor original persistido |
| oferta_horario.expira_em | TIMESTAMP TZ | Sim | Prazo final para aceitar a oferta |
