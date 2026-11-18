# Diagrama de atividades

> Fluxo de negócio de agendamento

## Leitura

Decisões explícitas separam autorização e conflito. Depois da persistência, um fork inicia auditoria e notificação em paralelo, e o join só conclui quando ambos terminam. Falha no aviso não desfaz a reserva.

## Responsabilidades

As raias identificam solicitante, aplicação/domínio e adaptadores. Aplicação valida e coordena; domínio mantém invariantes; adaptadores registram auditoria e solicitam aviso. A figura explicita decisões, paralelismo e responsáveis conforme o AV3.
