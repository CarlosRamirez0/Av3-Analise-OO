# Diagrama de contexto

> Fronteira da PPI e integrações

## Leitura

O retângulo central é a fronteira da PPI; as caixas ao redor representam pessoas ou sistemas que interagem com ela. As setas indicam a direção principal da relação: administrador executa gestão e consulta de auditoria; psicólogo mantém perfil e agenda dentro dos vínculos autorizados; atendente realiza tarefas administrativas limitadas; o serviço externo envia notificações; o cliente autenticado consulta seus próprios agendamentos e responde à oferta por link restrito. O token não abre a conta, agenda geral ou histórico. A orientação não define contato ou troca de mensagens entre cliente e psicólogo; por isso, não existe essa interação na fronteira modelada. A figura apresenta contexto, não sequência temporal, autorização detalhada nem estrutura interna. Prontuário clínico e integração bidirecional com calendário estão fora da fronteira.

## Decisão

Atendente e notificação são opções tornadas explícitas nesta proposta. O cliente não tem canal direto com o psicólogo pela PPI; o link é exclusivo à resposta da oferta. Portal ou comunicação direta não fazem parte do escopo modelado e dependeriam de decisão em uma versão futura.

## Rastreabilidade

Visão e RNF de segurança; RF-001 a RF-015, incluindo painel geral, consulta autorizada ao histórico mínimo e consulta do cliente aos próprios agendamentos.
