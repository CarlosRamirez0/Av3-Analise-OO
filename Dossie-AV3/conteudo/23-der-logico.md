# DER lógico

> Entidades, chaves e cardinalidades

## Leitura

Cada caixa representa uma tabela e lista suas chaves e alguns campos. PK identifica a chave primária; FK aponta para a PK de outra tabela; UQ indica valor único; o ponto de interrogação marca referência opcional. As setas apontam da tabela referenciada para a tabela que guarda a FK. O rótulo é lido na ordem das pontas da seta; cada número informa quantas linhas daquela tabela podem se relacionar com uma linha da tabela oposta. Por exemplo, CARGO -> USUARIO com 1 : 0..* significa que cada conta possui exatamente um cargo obrigatório e que um cargo pode classificar muitas contas. PSICOLOGO e CLIENTE são perfis 1:0..1 da conta USUARIO. A FK psicologo_id nas tabelas dependentes referencia PSICOLOGO.usuario_id. PSICOLOGO_AREA é associativa porque cada psicólogo pode ter várias áreas e cada área pode pertencer a vários psicólogos. A aplicação decide as operações conforme cargo e contexto, sem tabela que associe cargos a permissões.

O vínculo profissional guarda um psicólogo, um cliente, datas e situação; seu histórico permite encerrar relações sem apagar registros. AGENDAMENTO guarda a reserva, com uma FK opcional para o agendamento anterior que foi substituído numa remarcação; o registro antigo permanece. ATENDIMENTO é opcional e único para cada agendamento (0..1), e guarda somente resultado e horários mínimos. A entrada de espera pertence ao cliente e pode gerar várias ofertas; cada oferta pertence a uma entrada e a um psicólogo. A FK única e opcional oferta_horario.agendamento_id liga uma oferta aceita a, no máximo, um agendamento, e um agendamento pode vir de, no máximo, uma oferta. O token é armazenado apenas como hash. O cliente possui conta vinculada ao seu perfil; o link da oferta não expõe credenciais, agenda geral nem histórico de atendimento.

## Restrições

Email/login é único; cada conta tem um cargo válido entre ADMINISTRADOR, PSICOLOGO, ATENDENTE e CLIENTE. A aplicação define quais operações cada cargo executa e verifica contexto, vínculo profissional e titularidade; não existe cadastro de permissões por conta. Cargo PSICOLOGO exige perfil PSICOLOGO; cargo CLIENTE exige perfil CLIENTE; os perfis são exclusivos. FKs preservam integridade, mas a compatibilidade entre cargo e perfil exige regra de domínio/transação. Inícios devem preceder fins. Sobreposição temporal exige validação adicional além de FK simples. Remarcação precisa manter o mesmo cliente e psicólogo do registro substituído; a FK sozinha não impõe essa regra. A FK do ator é obrigatória para uma ação humana e só fica nula para evento automático. Contas são desativadas, não apagadas, para manter a autoria dos registros. Hash de token não é retornado, e a oferta expirada/consumida não pode ser reutilizada. Índices e estratégia de concorrência são decisões físicas posteriores.

## Leitura por visão

- Visão 1 - Usuários e autorização: CARGO contém os quatro cargos fixos; USUARIO possui FK obrigatória cargo_id, portanto cada conta tem exatamente um cargo e cada cargo pode classificar várias contas. Não há associação Cargo-Permissao; as regras são definidas na lógica do sistema e combinam cargo, vínculo ativo e contexto.
- Visão 2 - Perfis e vínculos: uma conta pode ter zero ou um perfil de psicólogo ou cliente, conforme seu cargo; quando o cargo for PSICOLOGO ou CLIENTE, o perfil correspondente é obrigatório. Psicólogo e área de atuação se relacionam por N:M. VINCULO_PROFISSIONAL registra, com datas e situação, a relação temporal entre um psicólogo e um cliente; ambos podem ter vários vínculos ao longo do tempo.
- Visão 3 - Agenda e atendimento: cada disponibilidade e agendamento pertence a um psicólogo; cada agendamento também pertence a um cliente. substitui_agendamento_id liga uma remarcação ao agendamento anterior. Um agendamento pode ter zero ou um atendimento; cada atendimento pertence a exatamente um agendamento.
- Visão 4 - Lista e ofertas: CLIENTE pode ter várias entradas de espera; cada entrada pode produzir várias ofertas. Cada oferta pertence a um psicólogo e a uma entrada e contém o horário, validade, estado e hash do token. O link permite apenas aceitar ou recusar a oferta.
- Visão 5 - Conversão da oferta: AGENDAMENTO e OFERTA_HORARIO têm uma relação opcional 1:1. Antes do aceite, a oferta não aponta para agendamento; depois, sua FK única referencia o agendamento criado. Cada reserva pode vir de no máximo uma oferta.
- Visão 6 - Auditoria: cada ação humana tem um usuário ator; uma conta pode gerar muitos eventos. Eventos automáticos podem não ter usuário associado. A trilha registra metadados, sem senha, token em claro ou conteúdo clínico.

## Observação

As seis figuras agrupam partes do mesmo modelo para facilitar a leitura; tabelas repetidas entre figuras são a mesma entidade, não cópias. O dicionário complementa tipos, nulabilidade, domínio, sensibilidade e origem. Além de ler as cardinalidades, confira os campos FK nas caixas: cada FK deve corresponder à associação desenhada e ao nome usado no dicionário. FKs garantem referência, mas não bastam para impedir sobreposição temporal nem para validar todas as regras de remarcação.
