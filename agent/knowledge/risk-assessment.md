# Metodologia GuardAI v1.0 de classificação de risco contextual

Esta metodologia é uma referência interna do projeto GuardAI. Ela organiza a conversa sobre risco de forma didática e contextual, separando o que foi observado de cenários ainda condicionais. Não é um padrão normativo, não substitui avaliações organizacionais e não deve ser apresentada como se fosse o CVSS ou outra ferramenta externa.

## Fórmula

**Risco = Impacto × Probabilidade**

Impacto e probabilidade são medidos em escala de 1 a 5. O resultado fica entre 1 e 25.

## Impacto

| Nível | Classificação | Critério objetivo |
|---:|---|---|
| 1 | Insignificante | Não há perda observável de confidencialidade, integridade ou disponibilidade, nem efeito relevante sobre pessoas, ativos ou operações no escopo analisado. |
| 2 | Pequeno | Há uma limitação local ou um efeito de baixa magnitude, com controles existentes; o pior cenário ainda não compromete dados, serviços ou usuários de forma relevante. |
| 3 | Moderado | O pior cenário causa uma perda relevante de confidencialidade, integridade ou disponibilidade, ou atrapalha uma parte das operações, sem dano amplo ou irreversível a pessoas. |
| 4 | Grave | O pior cenário envolve exposição ou alteração significativa de dados sensíveis, interrupção de um serviço importante ou efeito amplo em usuários ou operações. |
| 5 | Muito grave | O pior cenário causa dano grave e duradouro a pessoas, perda extensa de dados, violação de obrigações legais ou regulatórias ou parada crítica de um serviço central. |

Ao atribuir o nível, descreva o que poderia ser perdido e quem ou o que seria afetado. Use o pior cenário razoável descrito pela evidência, sem extrapolar para consequências não demonstradas.

## Probabilidade

| Nível | Classificação | Critério objetivo |
|---:|---|---|
| 1 | Rara | Não há evidência prática de ocorrência no escopo e a ação exigiria uma cadeia rara de condições, como acesso privilegiado, falha simultânea de vários controles ou um evento natural muito improvável. |
| 2 | Improvável | Há lacunas ou configurações incorretas relevantes, mas faltam condições de acesso ou execução; controles independentes ainda reduzem bastante a chance. |
| 3 | Possível | As condições podem existir e a ação é viável, mas não há evidência de ocorrência; a exploração depende de fatores variáveis como credenciais, rede e configuração. |
| 4 | Provável | Existem condições acessíveis ou caminhos repetidos para tentar a ação, e os controles observados não impedem de forma consistente a execução. |
| 5 | Muito provável | O caminho é direto e amplamente acessível no escopo, ou há evidência de que ele já funciona, sem dependência de condições raras. |

A probabilidade é uma estimativa contextual, não uma previsão garantida. Explique as premissas: exposição, habilidade ou acesso necessário, força dos controles e existência de evidência de tentativa ou execução.

## Matriz 5 x 5

Risco = Impacto (linha) × Probabilidade (coluna).

| Impacto \ Probabilidade | 1 Rara | 2 Improvável | 3 Possível | 4 Provável | 5 Muito provável |
|---|---:|---:|---:|---:|---:|
| **1 Insignificante** | 1 Baixo | 2 Baixo | 3 Baixo | 4 Baixo | 5 Médio |
| **2 Pequeno** | 2 Baixo | 4 Baixo | 6 Médio | 8 Médio | 10 Alto |
| **3 Moderado** | 3 Baixo | 6 Médio | 9 Médio | 12 Alto | 15 Alto |
| **4 Grave** | 4 Baixo | 8 Médio | 12 Alto | 16 Alto | 20 Crítico |
| **5 Muito grave** | 5 Médio | 10 Alto | 15 Alto | 20 Crítico | 25 Crítico |

## Classificação

| Pontuação | Classificação |
|---:|---|
| 1 a 4 | Baixo |
| 5 a 9 | Médio |
| 10 a 16 | Alto |
| 17 a 25 | Crítico |

As faixas da metodologia GuardAI v1.0 são fixas e não devem ser ajustadas para escopos com regras próprias. Quando uma metodologia externa for usada, identifique-a separadamente.

## Exemplo conceitual: impacto 4 e probabilidade 2

Suposições: um componente interno disponibiliza, sem validação de autorização, uma lista com o e-mail de muitos usuários (por exemplo, milhares). Esse componente é alcançável a partir de um serviço exposto, mas só depois que o atacante obtém credenciais que o cenário não fornece. A listagem foi observada apenas em um ambiente de teste isolado; não há evidência de uso real.

- Impacto 4: a exposição de uma lista com e-mails de muitos usuários é uma perda significativa de confidencialidade. Em volume, esses dados pessoais permitem contato direto e personalizado com as vítimas, favorecendo phishing, engenharia social e tentativas de fraude, e o efeito alcança muitas pessoas ao mesmo tempo. Isso atende ao critério de exposição significativa de dados pessoais em escala e ao efeito amplo em usuários do nível 4; a ausência de dados de saúde ou biométricos não muda a classificação, pois o critério também prevê o efeito amplo. O cenário não demonstra exposição de credenciais, dados financeiros ou operação centralizada, mas esses elementos não são necessários para a classificação.
- Probabilidade 2: faltam evidências de acesso ao componente interno e os controles ainda exigem um caminho condicional com credenciais.
- Pontuação: 4 × 2 = 8, classificação Médio.
- Severidade técnica: a análise pode indicar falha de autorização; o CVSS não é necessário nem deve ser substituído por este número.

## Exemplos complementares

- Impacto 1 e probabilidade 5: um ativo sem dados sensíveis e um evento cosmético, com pontuação Médio.
- Impacto 3 e probabilidade 4: uma falha que pode interromper parcialmente um serviço e é viável sem autorização especial, com pontuação Alto.
- Impacto 5 e probabilidade 1: uma falha com potencial de impacto muito grave, mas que exigiria uma cadeia de condições extremas e não foi observada no escopo; o risco é Médio apenas sob essas premissas, e a hipótese deve ser explicitada.

## Regras de uso

- Justifique cada nível com evidência, escopo e condições necessárias.
- Não atribua pontuação arbitrária quando faltarem informações essenciais.
- Marque achados hipotéticos como condicionais e indique o que precisaria ser verificado.
- Se a evidência não permitir definir impacto ou probabilidade de forma defensável, classifique o risco como indeterminado até obter mais informações.
- Mantenha a pontuação contextual separada da severidade técnica e de classificações externas.
- Este método não é matriz de risco numérica aprovada por uma norma específica e não substitui avaliação formal quando exigida.

## Limitações

A metodologia depende da qualidade das evidências e do entendimento do ambiente. Não representa uma garantia de ausência de riscos nem de segurança. Classificações mudam conforme exposição, controles, dados e contexto.