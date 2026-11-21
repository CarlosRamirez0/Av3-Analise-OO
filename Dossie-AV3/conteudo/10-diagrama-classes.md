# Classes de domínio

> Responsabilidades e relações principais

## Leitura

Cada caixa representa uma classe de domínio: nome no cabeçalho, dados no compartimento central e operações no compartimento inferior quando presentes. O sinal `-` indica atributo privado e `+` operação pública. `Usuario` concentra identidade, estado e um cargo; `Cargo` contém os quatro cargos fixos: Psicólogo, Administrador, Atendente e Cliente. `PerfilPsicologo` e `Cliente` são perfis 1:0..1 ligados à conta; são obrigatórios quando o cargo da conta é, respectivamente, PSICOLOGO ou CLIENTE, sem herança de identidade. A anotação `RegraAutorizacao` representa lógica interna da aplicação, que verifica cargo e contexto; não é uma classe de domínio, cadastro ou tabela persistente. `VinculoProfissional` registra período e situação e condiciona novo acesso profissional. `Agendamento` guarda intervalo e estado, permite confirmar/cancelar/remarcar e mantém referência ao registro anterior quando substituído; a remarcação mantém o mesmo psicólogo e cliente. `Atendimento` guarda somente resultado e horários e liga-se ao agendamento, formando histórico operacional consultável sob autorização. `EntradaListaEspera` registra preferência; cada `OfertaHorario` pertence a uma entrada e contém profissional, intervalo, validade, estado e hash do token. A composição entrada–oferta indica que a oferta é parte do ciclo de vida daquela solicitação; não significa apagar histórico em cascata. `Cargo`, `AreaAtuacao` e `RegistroAuditoria` são objetos de referência ou registros imutáveis; suas operações de consulta, configuração e persistência pertencem aos serviços de aplicação, não a mutadores públicos. Linhas nomeadas mostram associações; rótulos de multiplicidade devem ser lidos em cada extremidade, e N:M vira tabela associativa no DER.

## Multiplicidades e decisões

Um usuário tem zero ou um perfil profissional; um perfil pode manter vários vínculos, disponibilidades, agendamentos e ofertas. Cliente pode manter vínculos históricos com vários profissionais e entradas de espera. Uma entrada pode originar ofertas sucessivas; cada oferta converte em no máximo um agendamento, e cada agendamento vem de no máximo uma oferta. Confirmação da oferta revalida vaga e conflitos antes da conversão. Coleções N:M viram associações explícitas no modelo relacional.

## Limites

As operações públicas representam transições e validações, não acesso direto aos campos: `Agendamento` controla confirmação, cancelamento e remarcação; `OfertaHorario` controla aceite, recusa e expiração; `VinculoProfissional` controla encerramento; `Cliente` altera situação; e `Usuario` controla autenticação e bloqueio. As sequências devem continuar alinhadas a essas responsabilidades. Tipos de parâmetros e retornos são mostrados nas operações; `Cargo`, `AreaAtuacao` e `RegistroAuditoria` não expõem mutadores porque são referência configurada e registros imutáveis. Nenhum atributo de prontuário foi incluído.
