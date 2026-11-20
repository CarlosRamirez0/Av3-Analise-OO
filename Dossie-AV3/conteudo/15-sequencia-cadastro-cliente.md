# Sequência — cadastro de cliente

> Criação administrativa da conta que permite o primeiro acesso

## Fluxo

O cadastro é iniciado por administrador ou atendente autorizado; não há autocadastro nesta proposta. O ator informa os dados mínimos na interface, e o serviço valida cargo e contexto, verifica identificador único e persiste Usuario com cargo CLIENTE e o perfil Cliente associado. A operação é auditada. Depois da confirmação do cadastro, a conta ativa pode usar o fluxo de autenticação do UC-01. Se ainda não existe conta, o cliente não consegue entrar.

## Credencial inicial

A credencial precisa ser criada ou ativada de forma segura sem que o atendente a conheça em texto puro. O canal e o procedimento de entrega/ativação ainda precisam ser definidos pela organização antes da implementação; o diagrama não presume envio por e-mail, senha temporária ou link de ativação. Credencial inválida ou conta não ativa segue a recusa genérica descrita na sequência de autenticação.

## Exceções

Ator sem autorização, identificador duplicado, dados obrigatórios inválidos ou falha ao persistir conta/perfil impedem a conclusão do cadastro. O sistema não deve deixar conta sem perfil CLIENTE correspondente nem registrar segredo em auditoria.

## Rastreabilidade

UC-04, UC-01, RF-005, RF-001, RN-001 e RN-003; classes Usuario, Cargo, Cliente, RegraAutorizacao e RegistroAuditoria; tabelas usuario, cargo, cliente e registro_auditoria. A decisão sobre a credencial inicial permanece pendente.
