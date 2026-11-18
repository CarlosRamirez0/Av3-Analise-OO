# Classes de domínio

> Responsabilidades e relações principais

## Leitura

Usuario concentra identidade e estado; PerfilPsicologo é opcional e ligado à conta. Papel/Permissao compõem autorização. VinculoProfissional representa temporalidade. Agendamento guarda intervalo e estado; Atendimento guarda resultado operacional mínimo. EntradaListaEspera contém preferência e situação da fila. OfertaHorario materializa cada proposta e guarda profissional, intervalo, estado, validade e hash do token.

## Multiplicidades e decisões

Um usuário tem zero ou um perfil profissional; perfil pode manter vários vínculos, disponibilidades, agendamentos e ofertas. Cliente pode ter vínculos históricos com vários profissionais e preferências de fila. Uma entrada de espera pode gerar ofertas sucessivas; cada oferta convertida está associada a no máximo um agendamento. Coleções N:M viram associações explícitas no modelo relacional.

## Limites

Operações precisam ser refinadas no modelo final a partir das sequências. Nenhum atributo de prontuário foi incluído.
