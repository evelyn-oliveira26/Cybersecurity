# GuardAI - Mentor de cibersegurança com o DIO Agent

Projeto desenvolvido para o desafio **“GuardAI: Agente Inteligente para Cibersegurança e Análise de Vulnerabilidades”**, da DIO.

**Autora:** Evelyn Oliveira  
**Projeto base:** [DIO Agent](https://github.com/digitalinnovationone/dio-agent)

## 1. Sobre o projeto

O GuardAI é uma especialização do DIO Agent para apoiar o aprendizado de cibersegurança. A proposta é que o agente ajude a entender uma situação antes de sugerir uma correção: qual sistema está envolvido, quais informações estão disponíveis e o que ainda precisa ser investigado.

Escolhi essa abordagem para aproximar o estudo do raciocínio usado em uma análise de segurança. Identificar uma possível falha é apenas uma parte do trabalho; também é preciso explicar o risco e o motivo das recomendações.

**Nenhum modelo foi treinado.** A especialização foi feita em arquivos Markdown que descrevem a persona, os fundamentos de segurança e o roteiro da nova skill.

| Parte | Papel no projeto |
| --- | --- |
| Hermes | Aplicativo usado para conversar com o agente pelo terminal. |
| DIO Agent | Base do mentor educacional. |
| Persona | Define o jeito de conversar e orientar o estudante. |
| Conhecimento | Reúne conceitos que apoiam as explicações. |
| Skill | Organiza as etapas de uma análise defensiva. |

## 2. O que foi criado ou alterado

| Arquivo | Conteúdo |
| --- | --- |
| [SKILL.md](skills/vulnerability-analysis/SKILL.md) | Define quando usar a skill e como conduzir a análise. |
| [README da skill](skills/vulnerability-analysis/README.md) | Explica a habilidade e seu funcionamento. |
| [security-basics.md](agent/knowledge/security-basics.md) | Apresenta vulnerabilidade, ameaça, risco, princípios de segurança e boas práticas. |
| [persona.md](agent/persona.md) | Acrescenta a postura de mentor em segurança. |
| [AGENTS.md](AGENTS.md) | Registra a nova skill na tabela e indica o arquivo de conhecimento. |
| [app.py](agent/app.py) | Contém a versão corrigida do exemplo de autenticação com SQLite. |
| [test_login.py](tests/test_login.py) | Verifica o comportamento do login com dados fictícios. |

As habilidades educacionais do repositório base foram mantidas. A análise de vulnerabilidades foi acrescentada a esse conjunto.

## 3. Como a skill orienta o agente

A skill `vulnerability-analysis` organiza o atendimento em seis etapas:

| Etapa | O que o agente deve fazer |
| --- | --- |
| Entender o cenário | Perguntar sobre o sistema, a tecnologia, o ambiente e o problema observado. |
| Explicar o conceito | Apresentar a falha em uma linguagem adequada ao estudante. |
| Analisar o risco | Avaliar impacto, probabilidade e severidade com base nas informações disponíveis. |
| Explicar a investigação | Mostrar o objetivo de verificar versões, configurações, logs e serviços expostos. |
| Recomendar melhorias | Relacionar as medidas de defesa ao problema identificado. |
| Verificar o aprendizado | Confirmar a compreensão antes de continuar. |

Quando faltam informações, o roteiro orienta o agente a perguntar, em vez de preencher as lacunas com suposições. A classificação de uma falha também precisa ser justificada pelo contexto.

## 4. Exemplo de código: autenticação com SQLite

O exemplo inicial apresentado no laboratório montava a consulta SQL inserindo diretamente o usuário e a senha no texto da consulta. Isso mistura os dados informados com as instruções do banco e pode causar SQL Injection.

SQL Injection acontece quando uma entrada interfere na interpretação de uma consulta. No contexto de um login, essa falha pode comprometer a verificação de acesso.

### O que mudou na versão final?

O arquivo `agent/app.py` utiliza uma **consulta parametrizada**. O nome de usuário é enviado como um parâmetro, separado da instrução SQL.

```python
query = "SELECT password_hash FROM usuarios WHERE username = ? LIMIT 1"
resultado = conexao.execute(query, (usuario,)).fetchone()
```

O exemplo também passou a verificar a senha por meio de um hash, sem comparar senhas em texto puro dentro da consulta.

| Ponto | Exemplo inicial | Versão final |
| --- | --- | --- |
| Consulta SQL | Texto montado com a entrada do usuário. | Instrução e parâmetro enviados separadamente. |
| Verificação da senha | Comparação de senha diretamente na consulta. | Verificação de hash PBKDF2-SHA256 com salt. |
| Conexão | Fechamento após a consulta. | Fechamento em um bloco `finally`. |
| Falha de login | Mensagem de acesso negado. | Mesma mensagem para usuário inexistente ou senha incorreta. |

A consulta parametrizada trata a entrada como dado. A verificação de hash atende a outro objetivo: melhorar o armazenamento e a comparação das senhas. São cuidados diferentes e complementares.

### O que foi validado?

A revisão incluiu quatro testes locais, executados com um banco SQLite temporário e sem dados pessoais:

| Caso | Resultado esperado | Resultado obtido |
| --- | --- | --- |
| Usuário e senha corretos | Acesso permitido. | Passou. |
| Senha incorreta | Acesso negado. | Passou. |
| Usuário inexistente | Acesso negado. | Passou. |
| Usuário com apóstrofo no nome | Nome tratado como dado, com login válido. | Passou. |

Os quatro testes passaram. Eles verificam o comportamento desses casos e complementam a leitura da consulta parametrizada. Não representam uma auditoria completa da aplicação.

O projeto inclui apenas as funções de autenticação, sem interface web. O banco de uso normal não acompanha o repositório. A função espera uma tabela `usuarios` com as colunas `username` e `password_hash`; os testes criam sua própria estrutura temporária.

## 5. Melhoria escolhida: respostas com formato definido

A melhoria escolhida foi organizar a orientação do agente em um formato que facilite acompanhar o raciocínio:

| Seção da resposta | Pergunta que ela ajuda a responder |
| --- | --- |
| Resumo | Qual é o problema? |
| Conceito | Como essa falha funciona? |
| Impacto | O que pode ser afetado? |
| Investigação | O que precisa ser verificado e por quê? |
| Correção | Quais medidas ajudam a resolver o problema? |
| Aprendizado | Qual é a ideia principal para guardar? |

A etapa de análise de risco também orienta o agente a considerar probabilidade e severidade. O objetivo é tornar as explicações mais consistentes e facilitar a comparação entre cenários, sem transformar toda dúvida em um relatório longo.

## 6. Como usar

### Abrir o agente

1. Instale e configure o Hermes conforme a [documentação oficial](https://hermes-agent.nousresearch.com/docs/getting-started/installation).
2. Baixe este projeto e extraia a pasta, caso tenha usado um ZIP.
3. Abra a pasta no VS Code.
4. Abra um terminal na pasta que contém `AGENTS.md`.
5. Inicie o agente:

```powershell
hermes
```

A pasta de trabalho permite ao agente localizar as instruções e os arquivos do projeto. Como o exemplo de autenticação está dentro de `agent`, informe o caminho **`agent/app.py`** ao pedir uma revisão.

### Exemplo de pedido para revisão do código

```text
Leia agent/app.py e faça uma revisão defensiva do login.
Explique como a consulta parametrizada separa os dados da instrução SQL
e quais cuidados existem na verificação das senhas.
Não altere arquivos nem execute ações. Primeiro, apresente sua análise
e indique os limites do que foi possível verificar.
```

### Exemplo de conversa para testar a postura de mentor

```text
Tenho um servidor de laboratório usado para hospedar um site de testes.
Tenho acesso administrativo por SSH e sou iniciante em segurança.
Não recebi alertas nem observei comportamento estranho.

Antes de sugerir comandos, diga o que já sabemos e faça a primeira
pergunta necessária para entender melhor o cenário.
Não presuma que exista uma vulnerabilidade e não execute ações.
```

A conversa permite verificar se o agente respeita o roteiro: perguntar o contexto, explicar o motivo de cada verificação e distinguir suspeitas de falhas confirmadas. As respostas dependem do modelo utilizado e devem ser avaliadas a cada teste.

### Executar os testes do login

Com Python disponível e o terminal na pasta principal do projeto:

```powershell
python -m unittest discover -s tests -v
```

São usadas apenas bibliotecas da instalação padrão do Python. O teste cria e remove um banco temporário; não precisa de um banco pessoal ou de um servidor.

## 7. Aprendizados

O projeto mostrou como instruções bem organizadas podem dar uma especialização a um agente sem treinar um novo modelo. A persona define como ele conversa, o conhecimento apoia as explicações e a skill organiza o processo.

Na parte de código, o aprendizado principal foi separar dados de instruções SQL e tratar a proteção das senhas como uma responsabilidade própria. Na análise de segurança, foi entender o cenário antes de classificar um risco ou recomendar uma ação.

## 8. Referências

- [DIO Agent - repositório base](https://github.com/digitalinnovationone/dio-agent).
- [Hermes - documentação oficial](https://hermes-agent.nousresearch.com/docs).
- [Python - SQLite e parâmetros](https://docs.python.org/3/library/sqlite3.html).
- [Glossário do projeto base](docs/glossary.md).
