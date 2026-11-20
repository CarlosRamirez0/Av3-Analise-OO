# Sequência — gerenciar contas

> Administrador cria ou altera uma conta com autorização, integridade e auditoria

## Fluxo

Leia de cima para baixo no eixo do tempo. O administrador solicita uma operação pela interface de gestão. O serviço valida sessão, cargo e operação; em seguida consulta os dados atuais e verifica e-mail único, cargo fixo e compatibilidade do perfil. Na criação, salva a conta e, quando o cargo exigir, o perfil correspondente. Na edição, ativação ou bloqueio, atualiza a conta sem apagar seu histórico. A alteração confirmada é registrada na auditoria com ator, alvo, ação e resultado, sem incluir senha ou hash de credencial.

## Alternativas e exceções

Autorização negada, e-mail duplicado, cargo inválido, perfil incompatível ou falha de persistência interrompem a alteração. Uma conta existente permanece como estava se a operação falhar. A tentativa e seu resultado são auditados sem registrar segredo. A regra que impede bloquear a última conta administradora também é validada antes da gravação.

## Rastreabilidade

UC-02, RF-002/003/011, RN-002/003/006 e RNF-001/003; classes Usuario, Cargo, Cliente, PerfilPsicologo, RegraAutorizacao e RegistroAuditoria; tabelas usuario, cargo, cliente, psicologo e registro_auditoria.
