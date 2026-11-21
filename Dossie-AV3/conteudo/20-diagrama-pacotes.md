# Diagrama de pacotes

> Separação lógica e dependências

## Leitura

Cada retângulo é um pacote e seu texto descreve responsabilidades internas. As setas indicam dependência: apresentação chama aplicação; aplicação consulta regras do domínio; infraestrutura implementa portas de persistência, auditoria e notificação requeridas pelo núcleo. A direção deve manter o domínio independente de interface, banco e provedor. É uma separação lógica, não uma implantação em servidores diferentes.

## Princípios

Coesão por responsabilidade, acoplamento direcionado e substituição de adaptadores suportam manutenibilidade. A aplicação depende de contratos (`IAuth`, `IAgenda`, `IConsulta`, `IRepositorio`, `IAuditoria` e `IEvento`), enquanto componentes de infraestrutura os oferecem; assim, as regras centrais não dependem de banco ou provedor concreto. `IEvento` é o ponto de substituição do serviço de notificação. A proposta define o contrato, mas deixa provedores e canais concretos para decisão futura, pois não foram especificados.
