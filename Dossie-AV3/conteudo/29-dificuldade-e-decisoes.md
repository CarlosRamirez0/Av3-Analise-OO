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
| Prazo e volume | Artefatos incompletos/ilegíveis | Dividir responsáveis, revisão integrada e checklist |

## Decisões adotadas e alternativas

Conta de cliente não incluída (alternativa: portal futuro); não foi modelado canal de contato/mensagens entre cliente e psicólogo porque a orientação não o especifica; o link da lista de espera permite somente responder à oferta operacional. Também foram adotados psicólogo como perfil e não subtipo de identidade, vínculo temporal em vez de FK direta, atendimento mínimo separado de agendamento e lista de espera com confirmação humana em vez de alocação automática. As escolhas reduzem acoplamento, preservam histórico e limitam tratamento de dados.

## Pendências para validação

Fuso oficial, retenção, duração e tolerância de agenda, regra de cancelamento, múltiplos vínculos, campos cadastrais de contato, canal usado para enviar a oferta da lista de espera, prazo de oferta e limiares de qualidade. O grupo deve confirmar com docente/organização e atualizar os artefatos dependentes. Um canal para conversa direta cliente-psicólogo não foi solicitado nem incluído nesta versão.
