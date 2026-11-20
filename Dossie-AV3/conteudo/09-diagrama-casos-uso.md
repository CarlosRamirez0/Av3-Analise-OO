# Casos de uso

> Atores e objetivos funcionais

## Leitura

O diagrama foi separado em cinco visões por ator para facilitar a leitura das associações. O retângulo delimita funções da PPI; cada elipse é um objetivo do sistema; a linha liga o ator ao caso de uso. Os códigos UC-01 a UC-13 correspondem às especificações textuais, que detalham pré/pós-condições, fluxos e exceções. A autenticação é pré-condição transversal; cada operação também verifica cargo e contexto. As visões repetem apenas os casos compartilhados, sem representar operações ou dados duplicados.

## Relações

O diagrama não usa «include» ou «extend»: autorização é uma verificação transversal, e a resposta à oferta faz parte do fluxo de UC-10. O serviço de notificação é ator secundário de UC-10; envia avisos, sem decidir ou alterar a reserva.

## Cobertura

UC-01 a UC-13 e RF-001 a RF-015; as especificações textuais correspondentes apresentam objetivos, fluxos e exceções.
