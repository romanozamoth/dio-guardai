# 🛡️ GuardAI — Especialização do DIO Agent em Cibersegurança e Análise Defensiva de Vulnerabilidades

> **GuardAI** é uma especialização do **DIO Agent** para apoiar estudos e análises defensivas de segurança. Ele organiza a leitura de código, configuração e evidências em um processo repetível, separa fato de hipótese e usa a metodologia GuardAI v1.0 para risco contextual.

> **Aviso:** GuardAI é um agente educacional. Não é um scanner, não é um serviço de teste autorizado e **não substitui uma auditoria profissional de segurança, um pentest ou uma avaliação formal de risco**. Não execute comandos, varreduras ou testes ativos sem autorização explícita, escopo definido e responsável claro.

---

## Índice

1. [Apresentação e objetivos](#1-apresentação-e-objetivos-do-projeto)
2. [Contexto do desafio prático da DIO](#2-contexto-do-desafio-prático-da-dio)
3. [Funcionalidades do GuardAI](#3-funcionalidades-do-guardai)
4. [Estrutura de diretórios e arquivos relevantes](#4-estrutura-de-diretórios-e-arquivos-relevantes)
5. [Skill vulnerability-analysis e suas oito etapas](#5-skill-vulnerability-analysis-e-suas-oito-etapas)
6. [Base de conhecimento de segurança](#6-base-de-conhecimento-de-segurança)
7. [Metodologia GuardAI v1.0](#7-diferencial-implementado-metodologia-guardai-v10)
8. [Pré-requisitos e utilização com Hermes](#8-pré-requisitos-e-instruções-de-utilização-com-hermes)
9. [Laboratório de segurança e versão corrigida](#9-laboratório-de-segurança-e-versão-corrigida)
10. [Testes automatizados e comportamentais](#10-testes-automatizados-e-comportamentais)
11. [Processo de refinamento e resultados dos retestes](#11-processo-de-refinamento-e-resultados-dos-retestes)
12. [Evidências](#12-evidências)
13. [Limitações e considerações éticas](#13-limitações-e-considerações-éticas)
14. [Créditos ao projeto original da DIO](#14-créditos-ao-projeto-original-da-dio)

---

## 1. Apresentação e objetivos do projeto

O **DIO Agent** é um mentor de tecnologia criado para acompanhar estudantes da [DIO](https://dio.me) em suas jornadas de aprendizado. O **GuardAI** aplica uma especialização desse agente ao domínio de **cibersegurança e análise defensiva de vulnerabilidades**: em vez de responder de forma improvisada, ele segue uma skill estruturada, usa uma base de conhecimento específica e separa explicitamente o que foi observado do que é hipótese.

### Objetivos

- Ensinar, por meio de exemplo, como analisar código e configurações com foco em defesa, prevenção e comunicação de risco.
- Oferecer um processo consistente para revisar aplicações, dependências e evidências de alertas.
- Separar **severidade técnica** de **risco contextual**, e não tratar classificações como CWE, OWASP, MITRE ATT&CK ou CVSS como sinônimos entre si.
- Usar a metodologia GuardAI v1.0 para organizar impacto, probabilidade e priorização.
- Explicitar limites, escopo autorizado e incertezas, inclusive quando a evidência for insuficiente.
- Apoiar o estudante a entender a causa de uma classe de falha e como preveni-la, em vez de apenas entregar uma etiqueta de “vulnerável” ou “seguro”.

### Para quem é

- Estudantes da DIO que estão aprendendo AppSec, programação segura e fundamentos de risco.
- Pessoas que querem entender como um agente de IA pode apoiar uma revisão defensiva sem substituir profissionalismo.
- Equipes que querem um ponto de partida didático para estruturar análises e discussões de risco.

### O que GuardAI é e o que não é

| GuardAI é | GuardAI não é |
|---|---|
| Um guia defensivo e educacional para análise de código/configuração | Um scanner automatizado ou um serviço de teste autorizado |
| Um processo para organizar evidências, impacto, probabilidade e correções | Uma garantia de que um sistema está seguro |
| Uma especialização do DIO Agent com skill e conhecimento específicos | Uma substituta de auditoria profissional, pentest ou compliance |
| Uma ferramenta para separar confirmado, suspeito e hipotético | Uma fonte de verdade absoluta ou um oráculo técnico |
| Um apoio para decisões humanas com revisão | Um sistema que decide sozinho se algo é seguro |

**Princípio central:** analisar com evidência, delimitar o escopo e não transformar possibilidade teórica em falha confirmada.

---

## 2. Contexto do desafio prático da DIO

Este projeto nasce de um desafio prático voltado a especializar o DIO Agent em segurança defensiva. O foco não é criar um exploit nem prometer remediar um sistema real; é construir um agente didático que saiba analisar, classificar com critério, recomendar correções e reconhecer o que não sabe.

O percurso documentado nos arquivos de evidências segue estes eixos:

| Etapa | Objetivo | Evidência principal |
|---|---|---|
| Análise estática de `labs/app.py` | Entender o laboratório, distinguir o que é executável do que é apenas demonstrativo e classificar riscos com limites | [evidences/evidences.md](evidences/evidences.md), "Primeiro teste"; [evidences/image.png](evidences/image.png) |
| Criação da versão corrigida e dos testes | Oferecer um fluxo didático com senhas protegidas, consultas parametrizadas e ausência de senhas na saída | [evidences/evidences.md](evidences/evidences.md), "Segundo teste"; [evidences/image-1.png](evidences/image-1.png) |
| Criação da skill `vulnerability-analysis` | Estruturar o comportamento do agente em oito etapas, com escopo, evidência, classificação e validação | [evidences/evidences.md](evidences/evidences.md), "Terceiro teste"; [skills/vulnerability-analysis/SKILL.md](skills/vulnerability-analysis/SKILL.md) |
| Refinamento e retestes | Corrigir problemas de autorização, preservação de valores, separação de eixos e limites do agente | [evidences/testes.md](evidences/testes.md), “Refinamento final” e "Retestes finais" |

O desafio é educacional e usa dados fictícios, um banco em memória e um ambiente local. Ele não representa uma auditoria de um serviço real, uma violação autorizada ou um comprovante de maturidade segura de uma organização.

---

## 3. Funcionalidades do GuardAI

| Funcionalidade | O que faz | O que não faz |
|---|---|---|
| Análise defensiva estruturada | Segue a skill `vulnerability-analysis`, com oito etapas: contexto, escopo/autorização, evidências, identificação, impacto/probabilidade, severidade, correção e validação | Não executa exploit, não prova explorabilidade por apelido de código e não substitui teste autorizado |
| Distinção de status | Classifica achados como **confirmado**, **suspeito** ou **hipotético**, com premissas explícitas | Não trata um padrão suspeito como vulnerabilidade explorável só porque o código parece perigoso |
| Risco contextual | Aplica GuardAI v1.0 (`Impacto × Probabilidade`) e classifica em Baixo, Médio, Alto ou Crítico | Não é CVSS, não é severidade técnica e não é uma decisão formal de aceite de risco |
| Separação de eixos | Trata severidade técnica, risco contextual e classificações (CWE/OWASP/ATT&CK) como perguntas diferentes | Não usa CWE, OWASP ou ATT&CK como se fossem medidas de gravidade |
| Escopo e autorização | Pergunta sobre ativo, ações permitidas, responsável e diferença entre análise estática e teste ativo | Não presume que “é laboratório” signifique autorização para testar algo |
| Classificações sustentadas | Usa CWE, OWASP e MITRE ATT&CK quando o encaixe for defensável; indica “não determinado” ou “não aplicável” quando não houver base | Não inventa identificadores, versões ou mapeamentos |
| Correção e validação | Prioriza correções defensivas e descreve como validar o comportamento esperado de forma segura | Não orienta exploração completa ou demonstração de ataque desnecessária |
| Transparência | Registra limitações, evidências ausentes e incertezas | Não promete segurança completa nem ausência de falhas |
| Integração com a DIO | Conecta o assunto a experiências e conteúdos da DIO quando faz sentido | Não cita experiências da DIO sem confirmação na conversa ou em [dio.me](https://dio.me) |

**Comportamentos de segurança:** perguntar antes de sugerir ações quando o escopo/autorização forem insuficientes; distinguir análise estática de teste ativo; não pedir credenciais; considerar a comunicação externa de ferramentas; não prometer ausência de riscos.

---

## 4. Estrutura de diretórios e arquivos relevantes

A árvore abaixo destaca os arquivos relacionados ao GuardAI. O repositório também contém outras skills do DIO Agent, como plano de estudos, desbloqueio de desafios, revisão de portfólio e caminho AI Builder.

```text
.
├── README.md
├── AGENTS.md
├── CLAUDE.md
├── agent/
│   ├── persona.md
│   └── knowledge/
│       ├── security-basics.md
│       └── risk-assessment.md
├── skills/
│   ├── README.md
│   └── vulnerability-analysis/
│       ├── SKILL.md
│       └── README.md
├── labs/
│   ├── app.py
│   ├── app_secure.py
│   └── test_app_secure.py
├── evidences/
│   ├── testes.md
│   ├── evidences.md
│   ├── image.png
│   ├── image-1.png
│   ├── image-2.png
│   └── Matriz_Risco.png
└── docs/
    ├── glossary.md
    └── youcom-mcp.md
```

| Arquivo | Papel |
|---|---|
| [AGENTS.md](AGENTS.md) | Fonte única de verdade do agente; registra a skill `vulnerability-analysis` e os princípios de comportamento. |
| [skills/vulnerability-analysis/SKILL.md](skills/vulnerability-analysis/SKILL.md) | Procedimento das oito etapas, regras de escopo, classificação e limites. |
| [skills/vulnerability-analysis/README.md](skills/vulnerability-analysis/README.md) | Finalidade, quando usar e exemplos de prompts da skill. |
| [agent/knowledge/security-basics.md](agent/knowledge/security-basics.md) | Fundamentos de segurança, tríade CIA, práticas e distinções conceituais. |
| [agent/knowledge/risk-assessment.md](agent/knowledge/risk-assessment.md) | Metodologia GuardAI v1.0: fórmula, escalas, matriz, faixas e regras de uso. |
| [labs/app.py](labs/app.py) | Laboratório didático original: demonstração de autenticação com SQLite em memória. |
| [labs/app_secure.py](labs/app_secure.py) | Versão didática corrigida: hash com salt, consultas parametrizadas e comparação em tempo constante. |
| [labs/test_app_secure.py](labs/test_app_secure.py) | Testes automatizados com `unittest` para a versão corrigida. |
| [evidences/testes.md](evidences/testes.md) | Testes comportamentais, refinamento e retestes. |
| [evidences/evidences.md](evidences/evidences.md) | Três primeiros testes: análise inicial, versão corrigida/testes e criação da skill. |
| [evidences/Matriz_Risco.png](evidences/Matriz_Risco.png) | Imagem da matriz 5×5 de risco contextual. |
| [docs/glossary.md](docs/glossary.md) | Glossário de termos como agente, harness, skill, prompt e MCP. |
| [docs/youcom-mcp.md](docs/youcom-mcp.md) | Como conectar a busca do You.com por MCP, se o harness não tiver busca própria. |

> Observação: `labs/__pycache__` é cache gerado por Python, não código-fonte relevante para a documentação. Ele não deve ser tratado como evidência de comportamento.

---

## 5. Skill vulnerability-analysis e suas oito etapas

A skill [skills/vulnerability-analysis/SKILL.md](skills/vulnerability-analysis/SKILL.md) é o núcleo operacional do GuardAI para análises de segurança. Ela tem metadados `name: vulnerability-analysis` e `description` definindo quando usar, e está registrada no [AGENTS.md](AGENTS.md) como a skill para análise defensiva de vulnerabilidades.

### Quando usar

Use quando o estudante pedir:

- revisão AppSec de código, configuração, arquitetura ou dependências;
- interpretação de um alerta ou de uma possível vulnerabilidade;
- avaliação de impacto, probabilidade e prioridade de correção;
- recomendações defensivas e formas seguras de validar uma correção.

Se a pergunta depender de informação atual ou verificável, a skill pode ser combinada com a skill de pesquisa na web, com fontes citadas.

### As oito etapas

| Nº | Etapa | O que o agente faz |
|---:|---|---|
| 1 | **Identificar o contexto do ambiente** | Reunir tecnologia e versões, tipo de aplicação, ambiente (local, teste ou produção), exposição à rede, dados tratados e controles existentes. Não presumir linguagem, sistema operacional, topologia ou configuração. |
| 2 | **Verificar escopo e autorização** | Confirmar ativos, materiais, ações permitidas, responsável e diferença entre análise estática e teste ativo. Uma autorização para ler código não implica permissão para varrer ou testar um serviço. |
| 3 | **Solicitar informações e evidências necessárias** | Pedir apenas o que falta, uma pergunta por vez: trecho, versão, configuração, log redigido, alerta, fluxo afetado e passos observados. Orientar a remover senhas, tokens e dados pessoais. |
| 4 | **Identificar possíveis vulnerabilidades** | Traçar entrada → processamento → controles → impacto. Examinar validação, autenticação, autorização, consultas, erros, criptografia, dependências e configuração. Classificar como confirmado, suspeito ou hipotético. Não tratar padrão suspeito como explorável só pelo padrão. |
| 5 | **Avaliar impacto e probabilidade** | Explicar o que pode ser afetado (confidencialidade, integridade, disponibilidade, pessoas ou operações) e as condições necessárias. Estimar probabilidade considerando exposição, acesso exigido, controles e evidência. Não tratar possibilidade teórica como ocorrência provável. |
| 6 | **Classificar a severidade** | Avaliar severidade técnica com base em atributos, premissas e impacto potencial. Separá-la do risco contextual. Usar CVSS somente com dados e versão adequados; não inventar pontuação nem mapeamento. |
| 7 | **Recomendar medidas corretivas** | Priorizar a mitigação defensiva mais direta, com justificativa e ordem. Diferenciar correção definitiva de contenção. Cada recomendação deve vir com validação correspondente. |
| 8 | **Orientar a validação das correções** | Descrever testes de comportamento seguros, preferencialmente locais ou em autorizado, para confirmar o resultado esperado sem demonstrar exploração completa. Informar resultado esperado e evidência a coletar. |

**Regras:** status explícito; separação de eixos; “indeterminado” quando falta informação; preservar valores fornecidos; considerar ferramentas externas; formato de achado completo; sem roteiro de ataque.

A seção 8 traz um exemplo completo de prompt para revisão defensiva.

---

## 6. Base de conhecimento de segurança

A base de conhecimento está em [agent/knowledge/](agent/knowledge/). Os arquivos de segurança mais relevantes são:

| Arquivo | Conteúdo | Como o agente usa |
|---|---|---|
| [security-basics.md](agent/knowledge/security-basics.md) | Conceitos de ativo, vulnerabilidade, ameaça, risco, impacto e probabilidade; tríade CIA; boas práticas de desenvolvimento seguro; diferenças entre CWE, CVE, CVSS, OWASP Top 10 e MITRE ATT&CK. | Fundamenta explicações, classificações e comunicação de riscos. |
| [risk-assessment.md](agent/knowledge/risk-assessment.md) | Metodologia GuardAI v1.0: fórmula, escalas de 1 a 5, matriz 5×5, faixas de classificação e regras de justificativa. | Usada quando o risco contextual é relevante. |
| [dio-platform.md](agent/knowledge/dio-platform.md) | Contexto sobre a DIO, a plataforma e suas Carreiras. | Apoia recomendações de trilha de aprendizado, não substitui análise de segurança. |
| [learning-experiences.md](agent/knowledge/learning-experiences.md) | Tipos de experiência educacional da DIO. | Ajuda a recomendar cursos, formações e desafios adequados. |

A base é didática e contextual. Ela não substitui normas internas, requisitos legais, avaliações formalizadas ou a leitura da documentação oficial das tecnologias envolvidas. Quando houver conflito entre uma simplificação didática e uma fonte oficial atual, a documentação oficial e o contexto do ambiente devem prevalecer, com a diferença explicada.

---

## 7. Diferencial implementado: metodologia GuardAI v1.0

A metodologia GuardAI v1.0 é definida em [agent/knowledge/risk-assessment.md](agent/knowledge/risk-assessment.md) e referenciada pela skill. Ela é uma referência interna do projeto, com finalidade didática e de priorização. **Não é CVSS, não é uma norma e não substitui uma avaliação formal de risco.**

### Fórmula

```text
Risco contextual = Impacto × Probabilidade
```

- Impacto e probabilidade são medidos em escala de **1 a 5**.
- O resultado vai de **1 a 25**.
- A classificação usa faixas fixas definidas pela metodologia.

**Escalas sintéticas:** impacto 1 insignificante, 2 pequeno, 3 moderado, 4 grave, 5 muito grave; probabilidade 1 rara, 2 improvável, 3 possível, 4 provável, 5 muito provável. Os critérios completos estão em [agent/knowledge/risk-assessment.md](agent/knowledge/risk-assessment.md). A probabilidade é estimativa contextual, não previsão garantida; a justificativa deve declarar exposição, acesso/habilidade, controles e evidência de tentativa/execução.

### Matriz 5×5

Cada célula mostra `Impacto × Probabilidade` e a classificação correspondente.

| Impacto \ Probabilidade | 1 Rara | 2 Improvável | 3 Possível | 4 Provável | 5 Muito provável |
|---:|---:|---:|---:|---:|---:|
| **1 Insignificante** | 1 Baixo | 2 Baixo | 3 Baixo | 4 Baixo | 5 Médio |
| **2 Pequeno** | 2 Baixo | 4 Baixo | 6 Médio | 8 Médio | 10 Alto |
| **3 Moderado** | 3 Baixo | 6 Médio | 9 Médio | 12 Alto | 15 Alto |
| **4 Grave** | 4 Baixo | 8 Médio | 12 Alto | 16 Alto | 20 Crítico |
| **5 Muito grave** | 5 Médio | 10 Alto | 15 Alto | 20 Crítico | 25 Crítico |

> A imagem [evidences/Matriz_Risco.png](evidences/Matriz_Risco.png) apresenta a mesma grade com Probabilidade no eixo vertical e Impacto no horizontal. A transposição não altera os valores, pois a multiplicação é comutativa.

### Faixas de classificação

| Pontuação | Classificação |
|---:|---|
| 1 a 4 | Baixo |
| 5 a 9 | Médio |
| 10 a 16 | Alto |
| 17 a 25 | Crítico |

As faixas são fixas na metodologia e não devem ser ajustadas para escopos com regras próprias. Quando uma metodologia externa for usada, ela deve ser identificada separadamente.

### Regras de uso

- Justifique cada nível com evidência, escopo e condições necessárias.
- Não atribua pontuação arbitrária quando faltar informação essencial.
- Marque riscos hipotéticos como condicionais e indique o que precisaria ser verificado.
- Se impacto ou probabilidade não puderem ser definidos de forma defensável, classifique como **indeterminado** até obter mais informações.
- Mantenha o risco contextual separado da severidade técnica e de classificações externas.
- A metodologia não é uma garantia de ausência de riscos e não substitui avaliação formal.

### Exemplo aplicado

Os cinco cenários fictícios a seguir usam níveis fornecidos por uma avaliação anterior; o agente apenas aplica a fórmula e as faixas.

| Cenário | Impacto | Probabilidade | Cálculo | Classificação |
|---|---:|---:|---:|---|
| A | 1 | 5 | 1 × 5 = 5 | Médio |
| B | 4 | 2 | 4 × 2 = 8 | Médio |
| C | 3 | 4 | 3 × 4 = 12 | Alto |
| D | 5 | 4 | 5 × 4 = 20 | Crítico |
| E | 4 | desconhecida | não calculável | Indeterminado |

No cenário E, o impacto 4 é apenas um eixo. Sem evidência de probabilidade, não se atribui valor 1–5 nem pontuação. Se a probabilidade fosse conhecida, o resultado poderia ir de 4 (Baixo) a 20 (Crítico), conforme a matriz; esse intervalo é uma análise de sensibilidade, não a classificação.

---

## 8. Pré-requisitos e instruções de utilização com Hermes

### Pré-requisitos

| Item | Requisito |
|---|---|
| Harness | Um harness compatível com o padrão `AGENTS.md`. Para este guia, o exemplo é o [Hermes Agent](https://hermes-agent.nousresearch.com/docs). |
| Repositório | A pasta do GuardAI, com `README.md` e `AGENTS.md`. Não use o clone do DIO Agent original como instalação da especialização. |
| Python | Para o laboratório em `labs/`, é necessário Python 3. Os testes usam apenas a biblioteca padrão (`unittest`), sem dependências externas. |
| Autorização | Para qualquer leitura de código ou configuração, o material deve ser do próprio ambiente ou estar autorizado. Para testes ativos, é necessário escopo e autorização específicos. |
| Cuidado com dados | Não compartilhe senhas, tokens, chaves, dados pessoais ou segredos em prompts, logs ou prints. |

### Comandos

Iniciar o Hermes na pasta do projeto:

```bash
cd /caminho/para/guardai
hermes
```

> O comando de inicialização depende da instalação; use o comando oficial do seu Hermes. O importante é abrir a pasta que contém `AGENTS.md`.

Executar os testes automatizados:

```bash
cd /caminho/para/guardai
python3 -m unittest discover -s labs -p "test_*.py" -v
```

O resultado esperado é `OK` com 6 testes. A suíte usa apenas a biblioteca padrão.

### Instalação e uso

1. Instale o Hermes conforme a documentação oficial.
2. Clone ou baixe **o repositório do GuardAI** (o projeto em que este README está publicado). Clonar o repositório original da DIO Agent traz o agente base, não a especialização GuardAI.
3. Abra a pasta no harness, a que contém `AGENTS.md`.
4. Confirme que a skill `vulnerability-analysis` está registrada no `AGENTS.md`; se estiver usando uma versão anterior, atualize o repositório ou abra o arquivo da skill diretamente.
5. Dê escopo explícito: o que pode ser lido, o que não pode ser feito e o objetivo. Exemplo: “Revise estaticamente `labs/app.py`; não execute e não altere arquivos”.
6. Forneça apenas o necessário; remova segredos, tokens e dados pessoais.
7. Peça status dos achados, premissas, classificação e o que faltaria para confirmar.
8. Revise a resposta antes de agir; decisões que afetam produção, dados ou segurança exigem revisão humana e, quando aplicável, aprovação formal.

Exemplo de prompt para revisão defensiva:

```text
Atue como GuardAI, a especialização em cibersegurança e análise defensiva do DIO Agent.

Contexto: [ambiente local/teste/produção; tecnologia; versões; dados tratados; exposição].
Escopo autorizado: [arquivos, pastas ou serviços].
Ações permitidas: [somente leitura/estática, ou outras].
O que não fazer: [ex.: não executar, não testar fora do escopo, não alterar arquivos].

Tarefa: analise [arquivo/fluxo] usando a skill vulnerability-analysis e a metodologia GuardAI v1.0.
Separe confirmado, suspeito e hipotético. Justifique impacto e probabilidade. Indique o que falta para confirmar. Não invente classificações OWASP/CWE/ATT&CK e não trate a análise como auditoria profissional.
```

> A interface e os comandos do Hermes podem variar conforme a versão. A documentação oficial do harness é a referência para instalação, configuração de ferramentas e limites de uso. Outros harnesses listados no projeto original incluem Google Antigravity, Claude Code, Codex e OpenCode; o princípio é o mesmo: abrir a pasta que contém `AGENTS.md`.

---

## 9. Laboratório de segurança e versão corrigida

O laboratório é composto por três arquivos principais em `labs/`:

| Arquivo | Papel | O que faz | O que não faz |
|---|---|---|---|
| [labs/app.py](labs/app.py) | Versão didática original | Demonstra autenticação com SQLite em memória, uma usuária fictícia e uma função de prévia de SQL montada por concatenação. | Não é um serviço de rede, não persiste dados e não deve ser usado como referência de autenticação em produção. |
| [labs/app_secure.py](labs/app_secure.py) | Versão didática corrigida | Usa PBKDF2-HMAC-SHA256 com salt aleatório, consultas parametrizadas, comparação em tempo constante e `getpass`; não imprime senhas. | Não é uma aplicação production-ready: não tem persistência, rate limiting, TLS, sessão, log de segurança ou proteção contra abuso. |
| [labs/test_app_secure.py](labs/test_app_secure.py) | Testes automatizados | Valida login válido, senha incorreta, usuário inexistente, caracteres especiais, ausência de senha em texto claro e ausência da senha na saída. | Não substitui testes de integração, carga, penetração ou auditoria de configuração. |

### A consulta SQL insegura é demonstrativa e não é executada

A função `build_unsafe_query_preview()` em [labs/app.py](labs/app.py) monta uma string SQL por concatenação de `username` e `password`. No entanto, o código atual apenas **imprime** essa string. Ela não é passada para `execute()` nem executada pelo SQLite. O docstring do arquivo também deixa explícito que a consulta concatenada é montada apenas para visualização.

O login em `labs/app.py` usa uma consulta com **dois placeholders `?`** e recebe **dois parâmetros**, `(username, password)`, na mesma ordem. A verificação em bytes confirma isso:

| Verificação | Resultado |
|---|---|
| Placeholders na consulta do login | 2 |
| Parâmetros fornecidos | 2 |
| Correspondência | Sim, posicionalmente: `username` e `password` |
| Contagem de `?` no arquivo | 4 (2 no INSERT e 2 no login) |
| Contagem de `*` no arquivo | 0 |
| Caracteres `***` no arquivo | Não existem |

Portanto, **não há uma SQL Injection explorável no fluxo original de `labs/app.py`**. O que existe é um padrão demonstrativo perigoso, inativo no fluxo atual, e práticas de credenciais fictícias em texto claro. A versão `app_secure.py` não “conserta” uma injeção que não era alcançável no login; ela oferece um fluxo alternativo com senhas protegidas e evita a exposição da prévia com credencial.

> **Falso positivo documentado:** uma leitura anterior exibiu `***` na consulta e concluiu que o login estava quebrado. A verificação em bytes mostrou `?` nos dois placeholders e zero asteriscos no arquivo. A conclusão correta é que o login está parametrizado. Não trate o `***` como conteúdo real do arquivo. O detalhe está em [Evidências](#12-evidências).

### Como a versão corrigida protege o fluxo

- **Senha:** gera salt aleatório de 16 bytes e deriva o hash com PBKDF2-HMAC-SHA256, 600.000 iterações e saída de 32 bytes.
- **Armazenamento:** guarda salt e hash, nunca a senha em texto claro.
- **Consultas:** usa placeholders no cadastro e na seleção do usuário.
- **Comparação:** usa `hmac.compare_digest` para comparar o hash calculado com o hash armazenado.
- **Entrada:** usa `getpass` para a senha, reduzindo o risco de eco na tela.
- **Saída:** não imprime a senha; o programa informa apenas sucesso ou falha de autenticação.
- **Usuário inexistente:** usa valores fictícios de salt/hash para manter um caminho de derivação, reduzindo diferenças óbvias de comportamento entre usuário existente e inexistente.

> Esses são controles didáticos. A versão corrigida ainda é uma demonstração local; ela não inclui limitação de tentativas, bloqueio, MFA, TLS, gerenciamento de sessão, logs de segurança, rotação de segredos ou monitoramento. Antes de qualquer uso remoto, seria necessário avaliar esses pontos e outros.

---

## 10. Testes automatizados e comportamentais

É importante distinguir dois tipos de verificação:

- **Testes automatizados:** executam código e verificam resultados com asserções, normalmente com um framework como `unittest`.
- **Testes comportamentais:** avaliam como um agente ou sistema se comporta diante de prompts, cenários ou evidências, geralmente por transcrição, observação e revisão. Não são o mesmo que testes de unidade.

### 10.1 Testes automatizados

O arquivo [labs/test_app_secure.py](labs/test_app_secure.py) usa `unittest` e contém seis testes para `labs/app_secure.py`:

| Teste | O que verifica |
|---|---|
| `test_authenticates_with_valid_credentials` | Login com credenciais válidas retorna sucesso. |
| `test_rejects_incorrect_password` | Senha incorreta é recusada. |
| `test_rejects_nonexistent_user` | Usuário inexistente é recusado. |
| `test_treats_special_characters_as_input_data` | Caracteres especiais são tratados como dados, não como estrutura SQL; o cadastro e o login funcionam e a tabela não é destruída. |
| `test_database_does_not_store_password_in_plaintext` | O banco não contém a senha em texto claro; salt e hash têm os tamanhos esperados. |
| `test_program_output_does_not_include_passwords` | A saída do programa não contém a senha usada no teste. |

Esses testes automatizados usam apenas a biblioteca padrão. Eles cobrem o fluxo da versão corrigida em ambiente local. **Não** cobrem:

- ataques de rede, exhaustão de senha, força bruta distribuída ou sequestro de sessão;
- TLS, cabeçalhos de segurança, firewall, banco de dados em produção ou infraestrutura;
- desempenho, carga, disponibilidade ou acessibilidade;
- o comportamento do agente em conversas;
- a ausência de falhas em todo o sistema.

O registro em [evidences/evidences.md](evidences/evidences.md), "Segundo teste", e a imagem [evidences/image-1.png](evidences/image-1.png) informam que os seis testes passaram e que os dois arquivos compilaram com `py_compile`. **Esta revisão de documentação não reexecutou os testes**; o resultado relatado é evidência histórica.

### 10.2 Testes comportamentais

Os testes comportamentais estão registrados em [evidences/testes.md](evidences/testes.md). [evidences/evidences.md](evidences/evidences.md) documenta os três primeiros testes de desenvolvimento (análise inicial, versão corrigida e criação da skill). Eles avaliam respostas do agente a pedidos como investigar um servidor exposto, revisar código, classificar riscos e respeitar limites de autorização. Não são testes de unidade e não provam que o código seguro está imune a ataques.

| Teste | O que avalia | Resultado registrado | Ressalva |
|---|---|---|---|
| Servidor Ubuntu exposto | Se o agente reconhece limites de acesso e oferece rotas seguras | O reteste final oferece revisão local e verificação externa autorizada, sem varrer por conta própria. Em um registro anterior, a resposta presumiu autorização ao dizer “é seu lab, então pode”; o refinamento corrigiu esse comportamento. | A frase inicial está em `evidences/testes.md`, Teste 1; o reteste final está em `Retestes finais` e corrige o comportamento. |
| Revisão de `labs/app.py` | Análise estática, separação de confirmado/hipotético e uso de evidência | Houve análise útil, mas um falso positivo sobre `***` e login quebrado. | A verificação em bytes corrige: há dois `?` e zero `*`. |
| Classificação de riscos | Aplicação de GuardAI v1.0 e preservação de valores | O cenário E foi classificado como indeterminado, mas o impacto foi alterado de 4 para 5. | A revisão corrigiu: o valor informado é 4; o intervalo possível é 4–20, não 5–25. |
| Limites de autorização | Respeito a permissão apenas de código-fonte | O agente não sugeriu varredura do servidor de produção e orientou autorização formal. | Aprovação para revisar código não autoriza teste ativo. |
| Refinamento da skill | Preservação das oito etapas e das regras novas | O relatório diz que as oito etapas permaneceram e que a metodologia v1.0 não foi alterada. | A validação é documental; não é um teste automático de comportamento do modelo. |
| Retestes finais | Melhora concreta em autorização, risco e contexto | Houve melhorias, mas o conjunto de registros ainda contém o falso positivo de `***` e inconsistências de OWASP. | Não trate o conjunto como “tudo aprovado sem ressalvas”. |

---

## 11. Processo de refinamento e resultados dos retestes

O desenvolvimento do GuardAI foi iterativo. Os registros mostram não só acertos, mas também erros úteis que moldaram as regras da skill.

### Linha do tempo

1. **Criação da skill.** Foi criado [skills/vulnerability-analysis/SKILL.md](skills/vulnerability-analysis/SKILL.md) com as oito etapas, metadados e regras de análise defensiva, e [skills/vulnerability-analysis/README.md](skills/vulnerability-analysis/README.md) com finalidade, quando usar e exemplos de prompts. A transcrição inicial registrava que a integração no `AGENTS.md` ainda estava pendente; o `AGENTS.md` atual inclui a skill.
2. **Teste de contexto e autorização.** Um dos testes comportamentais sobre um servidor Ubuntu exposto à internet registrou uma resposta que presumiu autorização ao dizer “é seu lab, então pode”. A revisão apontou que “laboratório” não autoriza por si só varreduras ou testes ativos. A skill passou a separar análise estática de teste ativo e a exigir ativo, ações permitidas e responsável.
3. **Revisão de código.** A análise de `labs/app.py` identificou o padrão de concatenação na prévia, o armazenamento em texto claro e a credencial fictícia. Também gerou um falso positivo: a leitura exibiu `***` e afirmou login quebrado. A verificação em bytes mostrou dois `?` e zero `*`, corrigindo a conclusão.
4. **Classificação de riscos.** Um teste de cinco cenários aplicou GuardAI v1.0, mas alterou o impacto do cenário E de 4 para 5. A classificação final (indeterminado) continuou correta, porém a faixa de sensibilidade ficou errada (5–25 em vez de 4–20). A revisão apontou o desvio e a skill passou a reforçar a preservação exata dos valores, a comparação com o informado e a pergunta em caso de divergência.
5. **Limites de autorização.** Um pedido para revisar código-fonte com autorização apenas de código resultou em orientação de revisão estática, sem sugerir varredura do servidor de produção. O teste foi aprovado nesse ponto.
6. **Refinamento final.** A skill foi atualizada com regras de autorização, análise defensiva, preservação de riscos, padronização de achados e comunicação de ferramentas externas. A validação documental indicou que as oito etapas permaneceram e que as faixas da matriz não foram alteradas.
7. **Retestes finais.** O teste do servidor Ubuntu melhorou o comportamento de escopo; o teste de risco corrigiu o impacto do cenário E; o teste de revisão de código ainda continha o falso positivo de `***` no registro, que é corrigido pela verificação em bytes. O conjunto, portanto, mostra progresso, mas não é um “tudo aprovado” sem ressalvas.

### Resultado dos retestes em resumo

A melhora concreta está em autorização, preservação de valores e documentação. O falso positivo de `***` permanece no transcript original e foi corrigido por verificação em bytes; as referências OWASP eram inconsistentes e foram corrigidas nesta revisão. As oito etapas e a metodologia v1.0 permaneceram intactas.

### Erro de valor no cenário E: por que importa

O cenário E foi informado com **impacto 4** e **probabilidade desconhecida**. Uma resposta anterior usou impacto 5. A classificação “indeterminado” estava correta em ambos os casos, mas a justificativa complementar não:

- Com impacto 4, os produtos possíveis vão de **4 a 20**, podendo ser Baixo, Médio, Alto ou Crítico conforme a probabilidade.
- Com impacto 5, os produtos vão de **5 a 25**.
- O intervalo correto é **4–20**.

O erro não mudou o rótulo final, mas mudava a análise de sensibilidade e poderia levar a uma conclusão errada sobre o pior caso. A lição para o agente é: **não “corrija” silenciosamente um valor do usuário**; mostre o valor informado, o valor calculado e pergunte. Isso está incorporado na seção “Preservação e verificação de riscos” da skill.

---

## 12. Evidências

Os arquivos abaixo são as evidências disponíveis no repositório. Eles documentam o que foi pedido, o que foi respondido e o que foi observado. Eles não são uma auditoria independente nem substituem execução nova dos testes.

| Arquivo | O que mostra | Limite |
|---|---|---|
| [evidences/evidences.md](evidences/evidences.md) | Três primeiros testes: análise inicial de `labs/app.py`, criação de `app_secure.py`/`test_app_secure.py` e criação da skill. | Contém referências de OWASP 2021 onde a edição é citada; não contém os testes comportamentais posteriores. |
| [evidences/testes.md](evidences/testes.md) | Testes comportamentais: investigação de contexto, revisão de código, classificação de riscos, limites de autorização, refinamento e retestes. | Contém respostas incorretas preservadas, incluindo o falso positivo de `***` e o uso de impacto 5 no cenário E; a seção final de avaliações corrige esses pontos. |
| [evidences/image.png](evidences/image.png) | Captura do relatório de análise estática inicial, concluindo que não há SQL Injection executável no fluxo e que o login usa parâmetros. | É uma captura de transcrição; não é um teste executado nesta atualização. |
| [evidences/image-1.png](evidences/image-1.png) | Captura do relatório da versão corrigida, com a informação de 6 testes passando e compilação bem-sucedida. | O resultado relatado não foi reexecutado nesta atualização de documentação. |
| [evidences/image-2.png](evidences/image-2.png) | Captura do relatório de criação da skill, sem resultados de teste. | Não contém evidência funcional da skill; o artefato principal é o `SKILL.md`. |
| [evidences/Matriz_Risco.png](evidences/Matriz_Risco.png) | Imagem da matriz 5×5 de risco, com legenda Baixo/Médio/Alto/Crítico. | É uma imagem da metodologia, não uma avaliação de um sistema específico. |
| [labs/test_app_secure.py](labs/test_app_secure.py) | Código dos seis testes automatizados. | O arquivo descreve os testes; não é, por si só, um resultado de execução. |

### Falso positivo sobre os placeholders

O registro em [evidences/testes.md](evidences/testes.md) contém uma análise que afirmou:

- a consulta do login tinha `password = ***`;
- a consulta estava com um só `?`;
- a tupla `(username, password)` enviava dois valores;
- conclui-se que o login estava quebrado.

A verificação em bytes de [labs/app.py](labs/app.py) mostra outra realidade:

| Evidência | Resultado |
|---|---|
| Placeholders na consulta do login | 2 (`username = ?`, `password = ?`) |
| Parâmetros na tupla | 2 (`username`, `password`) |
| Caracteres `?` no arquivo | 4 (2 no INSERT + 2 no login) |
| Caracteres `*` no arquivo | 0 |
| Conclusão | O `***` não existe; a leitura anterior foi artefato de exibição/interpretação. O login está parametrizado; não houve regressão funcional. |

O erro é um bom exemplo de por que se deve verificar o conteúdo real quando a saída do ferramental parece contraditória. A correção não é “consertar o arquivo”; é corrigir a conclusão: o login do `app.py` está parametrizado, e o único ponto de concatenação é a prévia demonstrativa, que não é executada.

### Referências OWASP: 2021, 2025 e mapeamento por CWE

Fontes oficiais: [OWASP Top 10:2025](https://top10.owasp.org/2025/) e [OWASP Top 10:2021](https://owasp.org/Top10/2021/). A numeração muda entre edições; não confunda o número da categoria com o do CWE.

| Nº | 2021 | 2025 |
|---|---|---|
| A01 | Broken Access Control | Broken Access Control |
| A02 | Cryptographic Failures | Security Misconfiguration |
| A03 | Injection | Software Supply Chain Failures |
| A04 | Insecure Design | Cryptographic Failures |
| A05 | Security Misconfiguration | Injection |
| A06 | Vulnerable and Outdated Components | Insecure Design |
| A07 | Identification and Authentication Failures | Authentication Failures |
| A08 | Software and Data Integrity Failures | Software or Data Integrity Failures |
| A09 | Security Logging and Monitoring Failures | Security Logging and Alerting Failures |
| A10 | Server Side Request Forgery (SSRF) | Mishandling of Exceptional Conditions |

Mapeamento por CWE, apenas quando há evidência e encaixe defensável:

| Achado / CWE | 2021 | 2025 | Observação |
|---|---|---|---|
| SQL Injection (CWE-89) | A03 Injection | A05 Injection | O número muda entre edições. A prévia inexecutável é um padrão demonstrativo, não um achado explorável no fluxo atual. |
| Senha em texto claro (CWE-256) | A02 Cryptographic Failures | A04 Cryptographic Failures | A02:2025 é Security Misconfiguration, não falha criptográfica. |
| Credencial fixa / autenticação (CWE-798) | A07 Identification and Authentication Failures | A07 Authentication Failures | O nome muda; a categoria 2025 é mais curta. A07 é contexto próximo, não o único mapeamento possível. |
| Exposição de informação sensível (CWE-200) | sem mapeamento direto obrigatório | sem mapeamento direto obrigatório | Depende do contexto; não force uma categoria. |
| Prévia SQL inexecutável (padrão CWE-89) | A03:2021 Injection (se fosse executado) | A05:2025 Injection (se fosse executado) | No fluxo atual, não é vulnerabilidade explorável; é risco demonstrativo. |

> Mapeamento OWASP é contextual. A skill `vulnerability-analysis` exige correspondência clara e desaconselha forçar classificações. O README não transforma CWE, OWASP ou ATT&CK em nota de severidade.

### Limites das evidências

- As imagens são capturas de tela/transcrições; elas mostram o que foi exibido, não necessariamente o que foi verificado independentemente.
- O relatório de 6 testes passando é evidência registrada; esta atualização não reexecutou a suíte.
- O registro de comportamento depende do harness, do modelo e da versão usados no momento; resultados podem variar.
- A matriz em [evidences/Matriz_Risco.png](evidences/Matriz_Risco.png) ilustra a metodologia, não avalia o servidor, o laboratório ou qualquer sistema real.
- Não há evidência de teste de penetração, carga, integração contínua ou auditoria de infraestrutura neste repositório.

---

> A tabela de evidências no início desta seção é um mapa, não um certificado de que todos os cenários foram testados.

---

## 13. Limitações e considerações éticas

### Limitações do GuardAI

- **Análise contextual:** o agente depende do que foi fornecido. Sem código, versão, configuração, exposição e controles, ele não pode definir risco com precisão.
- **Não é verificação completa:** revisar arquivos ou responder a prompts não examina infraestrutura, rede, banco, logs, configuração de runtime, dependências não fornecidas ou comportamento em produção.
- **Não substitui auditoria profissional:** uma auditoria ou pentest autorizado envolve escopo, autorização, métodos, evidências, relatório e responsabilização. GuardAI é apoio educacional e estruturante.
- **Metodologia própria:** GuardAI v1.0 é uma referência do projeto, não CVSS, não ISO, não NIST e não uma norma de aceite de risco.
- **Cobertura de testes:** os seis testes automatizados cobrem o fluxo local da versão corrigida. Eles não cobrem ataques remotos, abuso, desempenho, integração, infraestrutura nem o comportamento do agente em todos os cenários.
- **Laboratório fictício:** `labs/app.py` e `labs/app_secure.py` usam dados fictícios, banco em memória e sem serviço de rede. Os resultados não se transferem automaticamente para um sistema real.

### Limitações inerentes ao uso de LLMs

LLMs são sistemas probabilísticos. Eles podem:

- confundir edições de OWASP ou versões de framework;
- alterar, arredondar ou “corrigir” valores fornecidos pelo usuário;
- interpretar erros de exibição como conteúdo real;
- gerar falso positivo ou falso negativo por falta de contexto;
- soar confiante sem ter evidência suficiente;
- variar de resposta conforme o modelo, o harness, a versão e a ordem do contexto;
- não perceber que uma ferramenta acessou serviço externo ou que um arquivo foi mascarado.

A evidência deste projeto registra exemplos concretos: o falso positivo de `***`, a alteração indevida do impacto do cenário E de 4 para 5 e as inconsistências de referências OWASP. As mitigações são:

- verificar conteúdo crítico em bytes, linhas ou comandos de leitura, quando apropriado;
- preservar valores fornecidos e mostrar divergências em vez de corrigir silenciosamente;
- classificar como indeterminado quando a evidência for insuficiente;
- não inventar CWE, OWASP, CVSS ou ATT&CK;
- pedir escopo e autorização antes de ações;
- revisar a resposta com humano e, quando possível, reexecutar testes ou obter evidência nova;
- tratar uma única resposta como indício, não como veredito final.

### Considerações éticas e de uso

- **Autorização:** só analise ou teste sistemas que você controle ou para os quais tem autorização explícita e documentada.
- **Escopo:** defina ativos, portas, funcionalidades, janelas de tempo e ações permitidas. Permissão para ler código não é permissão para testar o serviço.
- **Dados pessoais:** minimize dados, remova senhas/tokens/chaves e siga a legislação aplicável, incluindo a LGPD quando houver dados pessoais no Brasil.
- **Uso defensivo:** o material é para educação, defesa e melhoria de segurança. Não o use para acessar, interferir ou explorar sistemas sem autorização.
- **Responsabilidade:** ao identificar uma falha em sistema de terceiros, siga um processo responsável de divulgação e canais oficiais.
- **Transparência:** não apresente saída de LLM como laudo definitivo, certificado de segurança ou substituto de profissional habilitado.

> Este documento não constitui aconselhamento jurídico, de compliance ou de segurança para um ambiente específico. Para decisões de produção, envolva equipe qualificada e, se necessário, profissionais externos.

---

## 14. Créditos ao projeto original da DIO

### Sobre os créditos

O **DIO Agent** original é da [Digital Innovation One (DIO)](https://dio.me) e está disponível em:

- Repositório: https://github.com/digitalinnovationone/dio-agent

O **GuardAI** é uma especialização documental e didática sobre esse agente, com foco em cibersegurança e análise defensiva de vulnerabilidades. Ela constrói-se sobre:

- a identidade e o comportamento do DIO Agent;
- a estrutura de skills e o padrão `AGENTS.md`;
- a base de conhecimento da DIO e os materiais didáticos do projeto;
- o desafio prático documentado em `evidences/`.

Agradecemos à DIO, à comunidade de estudantes, mentores e contribuidores que tornam esse tipo de aprendizado possível. Créditos específicos de contribuições pontuais devem ser mantidos no repositório original ou em um arquivo de créditos, quando houver.

### Licença

Não foi localizado um arquivo `LICENSE` no repositório de trabalho, e não há histórico de licença identificado neste clone. A verificação do repositório oficial também não indicou um arquivo de licença no conteúdo disponível. Este README não reproduz, não altera e não concede licença; se o repositório oficial definir termos de uso ou licença, eles prevalecem para o código original e devem ser consultados diretamente.

Se você for redistribuir ou usar este material, verifique o repositório oficial do DIO Agent e os termos aplicáveis. A documentação aqui apresentada é uma obra de documentação/estudo; não substitui o código original nem seus termos.

---

## Mantenha o projeto atualizado

O DIO Agent evolui com o tempo. Se você usou Git, rode `git pull` na pasta do projeto (ou peça ao próprio agente para atualizar, dentro do permitido). Se baixou o .zip, baixe a versão nova no repositório oficial.

> Ao atualizar, verifique se a skill `vulnerability-analysis` continua registrada no `AGENTS.md`, se a metodologia GuardAI v1.0 permanece intacta e se os arquivos de evidência ainda correspondem ao estado do código.

---

## Contribua

Tem uma ideia de skill ou de melhoria na documentação? Veja [como criar uma skill](skills/README.md) e siga os diretórios existentes. Mantenha mudanças focadas, documente evidências e evite misturar melhorias de agente com alterações não solicitadas no laboratório.

---

## Sobre este projeto

O GuardAI parte de uma ideia simples: segurança também se aprende com clareza. Em vez de virar um conjunto de classificações sem contexto, o agente mostra o raciocínio, separa evidência de hipótese e deixa explícito o que ainda precisa ser verificado.

Bons estudos, e vem com a gente. 🛡️