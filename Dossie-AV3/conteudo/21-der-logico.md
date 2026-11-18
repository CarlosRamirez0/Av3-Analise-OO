# DER lógico

> Entidades, chaves e cardinalidades

## Leitura

Associações N:M de conta-papel e papel-permissão usam tabelas associativas. Psicólogo é perfil 1:0..1 de Usuario. Vínculo mantém histórico temporal. Agendamento liga cliente e perfil profissional; Atendimento é 0..1 por agendamento. EntradaListaEspera contém preferência. OfertaHorario separa cada intervalo oferecido, profissional, validade e hash do token; após aceite pode originar um agendamento.

## Restrições

Email/login e códigos de papel/permissão são únicos; FKs preservam integridade. Sobreposição temporal exige validação adicional além de FK simples. Hash de token fica na oferta, é obrigatório enquanto ativa e não é reutilizado. Índices e estratégia de concorrência são decisões físicas posteriores.

## Observação

As cinco visões agrupam entidades relacionadas para permitir leitura das chaves e cardinalidades; o dicionário e o mapeamento complementam atributos e nulabilidade.
