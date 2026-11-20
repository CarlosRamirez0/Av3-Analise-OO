# Diagrama de atividades

> Fluxo de negócio de agendamento

## Leitura

O ponto preto marca início, retângulos arredondados são ações, losangos são decisões e as raias delimitam responsabilidade. Siga as setas: após informar cliente e intervalo, a aplicação valida identidade, tipo fixo da conta e vínculo; a saída “não” recusa e encerra. A saída “sim” leva à verificação da disponibilidade/conflitos; intervalo ocupado é informado sem gravar. Se estiver livre, persiste-se o agendamento e o fluxo se divide: auditoria e solicitação de aviso ocorrem em paralelo. A barra de junção reúne os caminhos e o círculo final encerra o processo. A falha de aviso não reverte persistência.

## Responsabilidades

As raias identificam solicitante, aplicação/domínio e adaptadores. Aplicação valida e coordena; domínio mantém invariantes; adaptadores registram auditoria e solicitam aviso. A figura explicita decisões, paralelismo e responsáveis conforme o AV3.
