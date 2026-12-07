# Fundamentos de segurança

Este arquivo reúne conceitos básicos para ajudar estudantes a compreender riscos e práticas de segurança em sistemas. Use as definições como ponto de partida: o contexto do ambiente, dos dados e dos controles muda a avaliação. A análise de risco considera fatores como ameaça, vulnerabilidade, impacto e probabilidade; não existe uma fórmula universal para todos os cenários.[1]

## 1. Conceitos fundamentais

- **Ativo:** algo que tem valor para uma pessoa ou organização e merece proteção.[1] Pode ser informação, uma conta, um serviço, um dispositivo ou uma operação. Exemplo: uma base de dados de clientes é um ativo porque contém informação necessária ao negócio e dados que precisam de proteção.[1]
- **Vulnerabilidade:** fraqueza em um sistema, processo, controle ou implementação que pode ser explorada ou acionada.[1] Exemplo: uma aplicação não verifica se a pessoa autenticada tem permissão para consultar determinado registro.[1]
- **Ameaça:** circunstância ou evento capaz de causar dano a ativos ou operações.[1] Pode ser intencional, como uma tentativa de acesso indevido, ou acidental, como uma falha operacional ou um erro de configuração.[1]
- **Risco:** possibilidade contextual de uma ameaça causar dano, considerando a vulnerabilidade, a chance de o cenário ocorrer e suas consequências.[1] Uma fraqueza isolada não determina, por si só, o risco: exposição, controles e valor do ativo também importam.[1]
- **Impacto:** consequência caso o evento ocorra.[1] Pode afetar pessoas, operações, dados, serviços ou ativos; avalie, entre outros fatores, possíveis perdas de confidencialidade, integridade e disponibilidade.[1][2]
- **Probabilidade:** estimativa da chance de o cenário ocorrer nas condições observadas.[1] Considere exposição, requisitos de acesso, facilidade de ocorrência e controles existentes; declare incertezas em vez de apresentar uma estimativa como certeza.[1]
- **Severidade:** forma de comunicar o grau de gravidade técnica de uma vulnerabilidade, de acordo com um método definido.[13] Pode ajudar na priorização, mas não é sinônimo de risco organizacional nem representa, sozinha, a probabilidade de exploração no ambiente específico.[13] O CVSS é um dos sistemas usados para expressar severidade técnica.[13]

Exemplo conceitual:
- **Ativo:** base de clientes.[1]
- **Vulnerabilidade:** falta de verificação de autorização ao consultar um registro.[1]
- **Ameaça:** tentativa de acesso indevido.[1]
- **Impacto possível:** exposição de dados, afetando confidencialidade.[1][2]
- **Probabilidade:** depende de a função estar acessível e dos controles existentes.[1]
- **Risco e severidade:** avalie o contexto do cenário e comunique a gravidade técnica pelo método escolhido.[1][13]

## 2. Tríade CIA

A tríade CIA representa **Confidencialidade, Integridade e Disponibilidade**, três objetivos usados para pensar na proteção de informações e sistemas.[2]

- **Confidencialidade:** permitir acesso e divulgação somente a quem tem autorização.[2] Exemplo: dados pessoais de um estudante não devem ficar visíveis para outras contas.[2]
- **Integridade:** proteger a exatidão e a completude, evitando alterações ou destruições não autorizadas.[2] Exemplo: uma nota não deve ser modificada por uma conta sem permissão.[2]
- **Disponibilidade:** manter informação e serviços acessíveis e utilizáveis quando necessários por pessoas autorizadas.[2] Exemplo: a plataforma deve continuar acessível durante o período em que os estudantes precisam realizar uma atividade.[2]

Uma falha pode afetar mais de um objetivo ao mesmo tempo. A tríade é uma base útil, mas autenticidade, privacidade e responsabilização também podem ser importantes conforme o contexto.[2]

## 3. Boas práticas de segurança

- **Princípio do menor privilégio:** conceda a cada pessoa, serviço ou processo somente as permissões necessárias para sua tarefa. Exemplo: uma rotina que consulta relatórios não precisa de permissão para apagar tabelas.[6]
- **Defesa em profundidade:** combine controles independentes para que a falha de uma barreira não deixe o sistema sem proteção. Exemplo: autenticação, autorização por recurso, consultas parametrizadas e monitoramento atendem a objetivos diferentes e se complementam.[3][5][6]
- **Validação de entradas:** confira se os dados atendem ao formato, tipo, tamanho e regras de negócio esperados. Prefira regras claras de aceitação; bloquear alguns caracteres não substitui controles específicos para cada uso.[4]
- **Consultas parametrizadas:** mantenha a estrutura SQL separada dos valores fornecidos. Assim, um valor é tratado como dado, não como parte da instrução SQL. Validação de entrada complementa a parametrização, mas não a substitui.[5]
- **Autenticação e autorização:** autenticação verifica quem é a pessoa ou serviço; autorização decide o que essa identidade pode fazer. Estar autenticado não concede acesso automático a todos os recursos.[6]
- **Armazenamento seguro de senhas:** não guarde senhas em texto claro nem use criptografia reversível para verificá-las. Use uma função de hash própria para senhas, com salt único e parâmetros de custo adequados, conforme orientação atual e requisitos do ambiente.[7]
- **Gestão de segredos:** proteja senhas de serviço, chaves e tokens contra inclusão em código, logs e repositórios públicos. Controle quem pode acessá-los, use armazenamento apropriado e tenha um processo para revogar ou substituir segredos expostos.[8]
- **Atualização de dependências:** mantenha inventário das bibliotecas e acompanhe avisos de segurança. Confirme se a versão usada é afetada, aplique atualização ou mitigação apropriada e valide compatibilidade; um alerta precisa ser avaliado no contexto do projeto.[9]
- **Monitoramento e registros:** registre eventos de segurança relevantes para investigação e detecção, proteja os registros contra acesso ou alteração indevidos e não grave senhas, tokens ou outros segredos.[10]

## 4. Referências e classificações

Esses recursos respondem a perguntas diferentes; não são equivalentes nem devem ser usados como rótulos intercambiáveis.

- **CWE (Common Weakness Enumeration):** catálogo e linguagem de classificação para tipos de fraqueza em software e hardware. Ajuda a descrever a causa ou a classe do problema; não é, por si só, o registro de uma ocorrência específica.[11]
- **CVE (Common Vulnerabilities and Exposures):** identificador e registro padronizado para uma vulnerabilidade divulgada publicamente. Ajuda pessoas e ferramentas a se referirem ao mesmo problema. O identificador não é uma pontuação de severidade, e nem todo problema local terá um CVE.[12]
- **CVSS (Common Vulnerability Scoring System):** sistema para comunicar características e severidade técnica de vulnerabilidades por meio de métricas e pontuação. A versão e os pressupostos importam; a pontuação não substitui a avaliação do impacto e do risco no ambiente da organização.[13]
- **OWASP Top 10:** documento de conscientização que agrupa riscos importantes para aplicações web. É uma referência para orientar aprendizado e discussão, não um catálogo completo de vulnerabilidades, um identificador único nem uma pontuação de risco. Confira a versão citada; a referência oficial consultada aqui é a edição 2025.[14]
- **MITRE ATT&CK:** base de conhecimento de táticas e técnicas de comportamento adversário observadas no mundo real. Ajuda a modelar ameaças e pensar em detecção; não classifica fraquezas de código nem atribui severidade a uma vulnerabilidade.[15]

Exemplo de como podem se relacionar:
- Um registro CVE pode descrever uma vulnerabilidade específica.[12]
- Uma CWE pode descrever o tipo de fraqueza relacionado.[11]
- Um CVSS pode comunicar a severidade técnica segundo as métricas de sua versão.[13]
- O OWASP Top 10 pode organizar o risco em uma categoria ampla de aplicação web.[14]
- O ATT&CK pode descrever comportamentos adversários relevantes.[15]
- Essas relações precisam ser verificadas caso a caso e não são automáticas.[11][12][13]

## Nota sobre avaliação de risco

Este material não define fórmula, pontuação própria nem matriz numérica de risco. Ao avaliar um caso, explique os fatores considerados, separe impacto de probabilidade e registre as limitações das evidências disponíveis.[1] Para classificações contextuais com evidências, use a metodologia GuardAI v1.0 em `agent/knowledge/risk-assessment.md`; ela é própria do projeto, não equivale ao CVSS e pode resultar em “indeterminado” quando faltarem informações essenciais.

## Referências para aprofundamento

As referências abaixo são fontes oficiais de NIST, OWASP, MITRE e FIRST. Consulte a publicação ou versão indicada para conferir o contexto e possíveis atualizações.

## Sources

[1] https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-30r1.pdf
[2] https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.199.pdf
[3] https://cheatsheetseries.owasp.org/cheatsheets/Secure_Application_Development_Cheat_Sheet.html
[4] https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html
[5] https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html
[6] https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html
[7] https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html
[8] https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html
[9] https://cheatsheetseries.owasp.org/cheatsheets/Vulnerable_Dependency_Management_Cheat_Sheet.html
[10] https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html
[11] https://cwe.mitre.org/about
[12] https://www.cve.org/About/Overview
[13] https://www.first.org/cvss/v4.0/specification-document
[14] https://top10.owasp.org/2025
[15] https://attack.mitre.org
