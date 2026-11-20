# Diagrama de objetos

> Instância de cenário de vínculo e agenda

## Cenário

Cada caixa sublinhada representa uma instância: identificador antes dos dois pontos, classe depois deles e valores fictícios abaixo. As ligações representam relações existentes neste cenário, não todas as relações possíveis. O objeto u1 possui o cargo Psicólogo e o perfil p1; esse perfil mantém vínculo ativo v1 com a conta-cliente u2, perfil c1, e participa do agendamento confirmado a1. O cliente também tem a entrada de espera l1 para buscar outro horário. Uma oferta concreta é separada da entrada e tem seu próprio ciclo de vida; o token é representado somente por hash e permanece restrito àquela oferta. Nomes e dados são inteiramente fictícios.

## Propósito

O cenário demonstra que vínculo, agendamento e lista de espera são relações distintas e que o cliente também possui uma conta com cargo próprio. Ele deve obedecer às multiplicidades de classes e ao limite de privacidade: não há senha em claro ou conteúdo clínico. O estado confirmado de a1 não implica atendimento concluído.
