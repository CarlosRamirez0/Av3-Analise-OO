# Discussão de dificuldade, riscos e decisões

> Análise crítica da proposta

## Avaliação geral

A dificuldade é alta como exercício de análise e integração documental; a dificuldade algorítmica é moderada porque não há implementação. O principal custo está em converter regras ambíguas em decisões explícitas e replicá-las corretamente em muitos artefatos.

## Riscos e mitigação

| Risco | Efeito | Mitigação |
| --- | --- | --- |
| Acesso sensível mal delimitado | Exposição de informação do cliente | Matriz ator × ação × recurso × vínculo; negação padrão |
| Diagramas divergentes | Equipe implementa interpretações incompatíveis | IDs estáveis e matriz atualizada a cada mudança |
| Agenda concorrente | Duas reservas para o mesmo intervalo | Regra invariável, sequência de revalidação e decisão transacional futura |
| Escopo clínico crescer | Coleta excessiva e risco de privacidade | Manter apenas resultado mínimo; conteúdo clínico fora do escopo |
| Norma citada sem aplicação | Perde evidência de qualidade | Ligar referência a critério, produto ou processo |
| Prazo e volume | Artefatos incompletos/ilegíveis | Distribuição de funções, revisão integrada dos artefatos e controle de consistência |

## Decisões adotadas e alternativas

Portal autenticado completo de autosserviço para o cliente não está no escopo (ele possui conta e pode consultar os próprios agendamentos); não foi modelado canal de contato/mensagens entre cliente e psicólogo porque a orientação não o especifica; o link da lista de espera permite somente responder à oferta operacional. Também foram adotados psicólogo como perfil e não subtipo de identidade, vínculo temporal em vez de FK direta, atendimento mínimo separado de agendamento e lista de espera com confirmação humana em vez de alocação automática. As escolhas reduzem acoplamento, preservam histórico e limitam tratamento de dados.

## Princípios de orientação a objetos

| Princípio | Decisão e evidência na PPI | Limite ou justificativa |
| --- | --- | --- |
| Abstração | `Usuario`, `PerfilPsicologo`, `Cliente`, `VinculoProfissional`, `Agendamento`, `Atendimento`, `EntradaListaEspera` e `OfertaHorario` representam conceitos com significado e regras próprias no domínio. | O modelo não inclui prontuário, diagnóstico, conversa clínica ou regras específicas de cada área porque não são necessários ao escopo aprovado. |
| Encapsulamento | Atributos aparecem privados (`-`) nas fontes das classes. Operações públicas concentram transições: `Agendamento.confirmar/cancelar/remarcar`, `OfertaHorario.aceitar/recusar/expirar`, `VinculoProfissional.encerrar` e `Usuario.ativar/bloquear/autenticar`. Isso evita alterar diretamente estado e histórico. | O diagrama é conceitual; contratos completos, validações e exceções devem ser detalhados antes da implementação. Campos como estado não devem receber mutadores públicos irrestritos. |
| Coesão | `Usuario` cuida de identidade e estado de conta; `VinculoProfissional`, do período de acesso profissional; `Agendamento`, da reserva; `Atendimento`, do resultado operacional; `OfertaHorario`, de uma oportunidade da fila. Os pacotes separam apresentação, aplicação, domínio e infraestrutura. | Painel e histórico são consultas agrupadas; não são motivo para concentrar regras de domínio numa classe onipotente. |
| Baixo acoplamento | Casos e regras centrais usam contratos de aplicação e portas (`IRepositorio`, `IAuditoria`, `IEvento`). Persistência SQL, auditoria e notificação ficam atrás de adaptadores no diagrama de componentes. | O diagrama expressa dependências planejadas, não implementação já testada. Provedores/canais concretos de aviso permanecem por definir. |
| Herança | Não há generalização entre `Usuario`, `PerfilPsicologo` e `Cliente`: os dois últimos são perfis associados à conta, e cargo é classificação fixa. | Um psicólogo não é um tipo de conta diferente com identidade própria; o vínculo 1:0..1 representa perfil sem duplicar credenciais. Não há hierarquia `Administrador`/`Atendente`/`Cliente` porque suas diferenças são autorização e contexto, não comportamento substituível demonstrado. |
| Polimorfismo | `IEvento.publicar(evento): ResultadoEnvio` define contrato usado pelo domínio; o adaptador de notificação oferece essa operação. A regra da agenda depende do contrato e pode usar outra implementação compatível sem conhecer o provedor. | O modelo não inventa dois canais ou fornecedores. A substituição de implementação é um ponto arquitetural previsto; variantes concretas e seu comportamento ficam para quando o canal for decidido. Não se afirma despacho dinâmico já implementado. |
| Composição | `EntradaListaEspera` compõe suas `OfertaHorario`: cada oferta é criada para uma única entrada, tem FK obrigatória e não existe sem sua solicitação de origem. A multiplicidade é 1 para 0..* e o losango está no lado da entrada no diagrama de classes. | Encerrar/cancelar a entrada não apaga ofertas nem auditoria; dependência de ciclo de vida não autoriza exclusão física de histórico. `Atendimento` não é composição de `Agendamento`, pois o histórico operacional deve ser preservado segundo retenção a definir. |
| SOLID — responsabilidade única (SRP) | Separar `Agendamento`, `Atendimento`, `OfertaHorario` e `RegistroAuditoria` dá a cada conceito uma razão principal para mudar; pacotes e componentes mantêm responsabilidades distintas. | O limite entre serviços de aplicação e entidades deve ser detalhado nas operações de todas as sequências. |
| SOLID — aberto/fechado (OCP) | Áreas de atuação são dados configuráveis e o contrato `IEvento` permite adicionar adaptador compatível sem alterar a regra central da agenda. | A extensão é arquitetural; canais e implementações adicionais não fazem parte do escopo confirmado. |
| SOLID — substituição de Liskov (LSP) | Qualquer implementação futura de `IEvento` deve respeitar o mesmo contrato de envio e resultado, sem enfraquecer suas garantias. | Não há hierarquia concreta de subclasses no modelo para demonstrar substituição hoje; o princípio é um critério para futuras implementações. |
| SOLID — segregação de interfaces (ISP) | Contratos separados (`IAuth`, `IAgenda`, `IConsulta`, `IRepositorio`, `IAuditoria`, `IEvento`) evitam uma interface única para funções sem relação. | Assinaturas e clientes de cada contrato devem ser refinados na arquitetura detalhada. |
| SOLID — inversão de dependência (DIP) | Componentes de domínio/aplicação dependem de portas de repositório, auditoria e evento; adaptadores concretos implementam essas portas. | É uma direção de dependência proposta nos diagramas, ainda sem implementação. |

Esta análise atende ao critério conceitual de evidenciar princípios no modelo. As afirmações sobre substituição e extensão descrevem contratos previstos, não comportamentos executados ou validados em software.

## Pendências para validação

Fuso oficial, retenção, duração e tolerância de agenda, regra de cancelamento, múltiplos vínculos, campos cadastrais de contato, canal usado para enviar a oferta da lista de espera, prazo de oferta e limiares de qualidade não foram definidos no enunciado e permanecem como decisões para uma implementação futura. Um canal para conversa direta cliente-psicólogo não foi solicitado nem incluído nesta versão.
