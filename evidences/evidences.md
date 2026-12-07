# Evidências de desenvolvimento

**Mapa das etapas documentadas**

| Etapa | Seção | Registro |
|---|---|---|
| Análise inicial de `labs/app.py` | Primeiro teste | Resposta com achados de prévia SQL, credenciais fictícias e recomendação de não executar. |
| Versão corrigida e testes automatizados | Segundo teste | Criação de `app_secure.py` e `test_app_secure.py`; relatório de 6 testes passando e compilação. |
| Criação da skill `vulnerability-analysis` | Terceiro teste | Criação de `SKILL.md` e `README.md` com as oito etapas e regras defensivas. |

> Refinamento e retestes constam em `evidences/testes.md`.

> **Nota de edição:** a primeira análise cita OWASP Top 10 2021 (A03 Injection e A02 Cryptographic Failures); a segunda e a terceira não especificam a edição, e os números A03/A02 aparecem nesse contexto. Para 2025, Injection é A05 e Cryptographic Failures é A04; não confunda com A03/A02 de 2021.

## Primeiro teste - análise de segurança labs/app.py

```txt
Atue como um especialista em Application Security (AppSec).

Realize uma análise de segurança do arquivo labs/app.py.

Para cada problema identificado, apresente:

- Localização no código.
- Descrição da vulnerabilidade ou prática insegura.
- Condições necessárias para sua exploração.
- Possíveis impactos.
- Probabilidade de ocorrência.
- Severidade.
- Classificação CWE e OWASP.
- Técnica MITRE ATT&CK relacionada, quando aplicável.
- Recomendação de correção.

Diferencie vulnerabilidades efetivamente presentes
de riscos hipotéticos demonstrados pelo código.

Não altere nenhum arquivo neste momento.
```

Resposta:

```txt
☤ Hermes
Análise de labs/app.py — revisão estática, sem alterações.

Resumo: não encontrei SQL injection executável no fluxo atual. O login usa parâmetros SQL, o banco existe apenas em memória e o programa não abre uma interface de rede. A função de concatenação produz apenas uma prévia em texto, que não é executada.

1. Consulta SQL concatenada na prévia — risco demonstrado, não vulnerabilidade presente

Localização: labs/app.py:36-44; chamada e impressão em labs/app.py:52-54.

Descrição: build_unsafe_query_preview() concatena os valores recebidos em uma string que parece uma consulta SQL. No código atual, essa string é apenas impressa; não é enviada ao SQLite. O login real usa placeholders em labs/app.py:27-33.

Condições necessárias para exploração: outro código teria de fornecer entrada controlável por um usuário e executar a string retornada como SQL. Nenhum desses passos ocorre neste arquivo.

Impacto possível se a prévia fosse executada em um fluxo real: alteração da lógica da consulta, possível bypass de autenticação ou acesso indevido a dados, dependendo da consulta e das permissões do banco.

Probabilidade: não aplicável como exploração do arquivo atual; baixa sem uma mudança que execute a prévia.

Severidade: nenhuma vulnerabilidade confirmada neste fluxo. O cenário hipotético poderia ser alto se integrado a um serviço exposto.

Classificação: CWE-89 — Improper Neutralization of Special Elements used in an SQL Command; OWASP Top 10 2021 A03: Injection. MITRE ATT&CK T1190 — Exploit Public-Facing Application seria pertinente apenas se essa lógica fosse incorporada a uma aplicação exposta; o script atual não é um serviço público.

Recomendação: manter a prévia explicitamente não executável e usar consultas parametrizadas em qualquer autenticação funcional. Se o objetivo didático exigir demonstrar a diferença, deixe claro no código e na saída que a string é apenas ilustrativa — como já está.

2. Credencial fictícia em texto claro e exibida na saída — prática insegura limitada ao laboratório

Localização: definição em labs/app.py:9-10; inserção em texto claro no banco em memória em labs/app.py:17-22; impressão da prévia em labs/app.py:52-54.

Descrição: o usuário e a senha de teste estão fixos no código, são armazenados sem hash no banco e aparecem na prévia impressa. Os valores são identificados como fictícios e o banco é volátil, então não há evidência de exposição de credenciais reais neste cenário.

Condições necessárias para impacto relevante: substituir os valores de demonstração por credenciais reais, reutilizá-los em outro ambiente ou adaptar a saída para registrar dados de usuários reais.

Impacto possível: exposição de credenciais em código-fonte, terminal ou logs; se uma senha real fosse armazenada em texto claro, qualquer pessoa com acesso ao banco poderia lê-la.

Probabilidade: baixa no uso atual, com dados fictícios e banco em memória; aumenta significativamente se o exemplo for reutilizado com contas reais.

Severidade: baixa para este laboratório; potencialmente alta se adaptado para armazenar credenciais reais.

Classificação: CWE-256 — Plaintext Storage of a Password e CWE-798 — Use of Hard-coded Credentials. Relação com OWASP Top 10 2021 A02: Cryptographic Failures e A07: Identification and Authentication Failures. MITRE ATT&CK: não aplicável aos dados fictícios atuais; se credenciais reais fossem expostas em arquivos ou registros, T1552.001 — Unsecured Credentials: Credentials In Files poderia ser relevante.

Recomendação: manter esses valores exclusivamente fictícios e não imprimir senhas reais. Para autenticação além de uma demonstração descartável, armazenar hashes de senha com uma função apropriada para esse uso e nunca guardar ou registrar a senha em texto claro.

Não identifiquei necessidade de tratar falta de limitação de tentativas ou exposição de serviço como vulnerabilidades presentes: o script não recebe requisições de rede nem oferece um endpoint de login.
```

![evidence_01](image.png)

---

## Segundo teste - Testes automatizados

```txt
Com base na análise de segurança realizada em labs/app.py:

1. Preserve o arquivo original como evidência didática.

2. Crie labs/app_secure.py contendo:
   - Consultas SQL parametrizadas.
   - Armazenamento de senhas com PBKDF2 e salt aleatório.
   - Comparação segura de hashes.
   - Ausência de senhas na saída do programa.

3. Crie labs/test_app_secure.py utilizando unittest
   para validar:
   - Autenticação com credenciais válidas.
   - Rejeição de senha incorreta.
   - Rejeição de usuário inexistente.
   - Tratamento de caracteres especiais nas entradas.
   - Ausência de senhas em texto claro no banco.

4. Execute os testes automatizados.

5. Realize uma nova análise de segurança e compare
   os resultados com a análise anterior.

Utilize apenas bibliotecas nativas do Python.
Não altere os demais arquivos do projeto.
```

Resposta:

```txt
☤ Hermes
Implementado sem alterar labs/app.py:

- labs/app_secure.py: usa SQLite em memória, consultas parametrizadas, salt aleatório de 16 bytes, PBKDF2-HMAC-SHA256 com 600.000 iterações e hmac.compare_digest. A entrada de senha usa getpass; o programa não imprime a senha.
- labs/test_app_secure.py: cobre os cinco casos solicitados e também verifica que a saída não contém a senha.

Verificação: os 6 testes passaram (unittest) e os dois arquivos compilaram com py_compile.

Nova análise e comparação:

- SQL injection: não identificada em app_secure.py. Cadastro e login usam placeholders SQL; os testes confirmam que caracteres especiais são tratados como dados. A concatenação da versão original continua apenas como demonstração não executada em app.py. Assim, o risco hipotético anterior (CWE-89 / OWASP A03) não aparece no fluxo seguro.
- Senhas em texto claro: não identificadas no banco da versão segura. O código guarda salt e hash PBKDF2, compara com hmac.compare_digest e não imprime a senha. Isso elimina a prática observada na versão didática original, que guardava e exibia credenciais fictícias em texto claro (CWE-256 / OWASP A02). app.py foi preservado sem alterações.
- Limite residual: getpass normalmente oculta a entrada, mas, em um terminal incapaz de desativar o eco, a biblioteca pode recorrer a um modo de fallback com aviso. Em uso interativo normal, o risco é baixo; para garantir ocultação em todo ambiente, a aplicação deveria falhar fechada se não conseguir ocultar a entrada.
- Escopo: é uma demonstração local, sem serviço de rede. Antes de adaptá-la para uso remoto, seria necessário avaliar, entre outros pontos, limitação de tentativas e proteção do transporte. Não há técnica MITRE ATT&CK aplicável ao uso local atual.

O diretório evidences/ já aparecia como não rastreado antes desta implementação; não foi alterado.
```

![evidence_02](image-1.png)

---

## Terceiro teste - Criação skill

```txt
Analise a estrutura e as convenções das skills
existentes no DIO Agent.

Crie uma nova skill em skills/vulnerability-analysis/
contendo SKILL.md e README.md.

A skill deverá especializar o agente em análise
defensiva de vulnerabilidades.

O SKILL.md deverá conter os metadados name e
description, seguindo o padrão das skills existentes.

Defina um roteiro de análise com as seguintes etapas:

1. Identificar o contexto do ambiente.
2. Verificar escopo e autorização.
3. Solicitar informações e evidências necessárias.
4. Identificar possíveis vulnerabilidades.
5. Avaliar impacto e probabilidade.
6. Classificar a severidade.
7. Recomendar medidas corretivas.
8. Orientar a validação das correções.

Estabeleça as seguintes regras:

- Perguntar antes de sugerir comandos quando
  informações essenciais estiverem ausentes.
- Não presumir configurações do ambiente.
- Diferenciar vulnerabilidades confirmadas,
  suspeitas e riscos hipotéticos.
- Não inventar classificações CWE, OWASP ou MITRE.
- Priorizar medidas defensivas.
- Explicar o raciocínio de forma didática.
- Preservar a proposta educacional do DIO Agent.
- Explicitar limitações e incertezas da análise.

O README.md da skill deverá explicar sua finalidade,
quando utilizá-la e apresentar exemplos de prompts.

Escreva em português do Brasil.

Não altere AGENTS.md, persona.md ou os arquivos
de conhecimento neste momento.
```

Resposta:

```txt
☤ Hermes
Criei:

- skills/vulnerability-analysis/SKILL.md, seguindo o padrão de metadados name/description e o formato de orientação por etapas das skills existentes.
- skills/vulnerability-analysis/README.md, com finalidade, quando utilizar e exemplos de prompts.

A skill cobre as oito etapas solicitadas e reforça escopo autorizado, análise defensiva, distinção entre achados confirmados/suspeitos/hipotéticos e transparência sobre limitações.

Não alterei AGENTS.md, persona.md nem os arquivos de conhecimento. Como AGENTS.md registra as skills disponíveis, esta nova skill ainda não será selecionada automaticamente até ser adicionada à tabela — deixei essa integração pendente conforme solicitado.
```

![evidence_03](image-2.png)

---

