# Classes de domínio

> Responsabilidades e relações principais

## Leitura

Cada caixa representa uma classe de domínio: nome no cabeçalho, dados no compartimento central e operações no compartimento inferior quando presentes. Usuario concentra identidade, estado e um cargo; Cargo contém os quatro cargos fixos: Psicólogo, Administrador, Atendente e Cliente. PerfilPsicologo e Cliente são perfis 1:0..1 ligados à conta; são obrigatórios quando o cargo da conta é, respectivamente, PSICOLOGO ou CLIENTE, sem herança de identidade. A classe RegraAutorizacao representa a lógica interna, que verifica cargo e contexto; não é cadastro nem tabela persistente. VinculoProfissional registra período e situação e condiciona novo acesso profissional. Agendamento guarda intervalo e estado, permite confirmar/cancelar/remarcar e mantém referência ao registro anterior quando substituído; a remarcação mantém o mesmo psicólogo e cliente. Atendimento guarda somente resultado e horários e liga-se ao agendamento, formando histórico operacional consultável sob autorização. EntradaListaEspera registra preferência; cada OfertaHorario contém profissional, intervalo, validade, estado e hash do token. Linhas nomeadas mostram associações; rótulos de multiplicidade devem ser lidos em cada extremidade, e N:M vira tabela associativa no DER.

## Multiplicidades e decisões

Um usuário tem zero ou um perfil profissional; um perfil pode manter vários vínculos, disponibilidades, agendamentos e ofertas. Cliente pode manter vínculos históricos com vários profissionais e entradas de espera. Uma entrada pode originar ofertas sucessivas; cada oferta converte em no máximo um agendamento, e cada agendamento vem de no máximo uma oferta. Confirmação da oferta revalida vaga e conflitos antes da conversão. Coleções N:M viram associações explícitas no modelo relacional.

## Limites

Operações precisam ser refinadas no modelo final a partir das sequências. Nenhum atributo de prontuário foi incluído.
