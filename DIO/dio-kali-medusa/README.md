# Segurança de autenticação com Kali Linux e Medusa

Registro de aprendizado e das práticas acompanhadas durante as aulas do desafio da DIO **“Criando um Ataque Brute Force de senhas com Medusa e Kali Linux”**.

**Autora:** Evelyn Oliveira

## 1. Sobre o projeto

Durante as aulas, acompanhei os exemplos e executei as atividades propostas para compreender tentativas de autenticação em um ambiente vulnerável de laboratório. Este repositório organiza essa experiência, os conceitos estudados e as medidas de prevenção relacionadas aos cenários apresentados.

O foco foi relacionar o uso das ferramentas aos fundamentos de segurança: identificação dos serviços, organização de usuários e senhas de teste, interpretação das respostas e proteção dos mecanismos de autenticação.

## 2. Conteúdos das aulas

| Etapa | Conteúdos abordados |
| --- | --- |
| Fundamentos | Principais tipos de ataques, password spraying e credential stuffing. |
| Ferramentas | Apresentação de Hydra, Ncrack, John, WPScan e Patator no Kali Linux. |
| Ambiente | Kali Linux, Metasploitable 2 e comunicação com a máquina vulnerável. |
| Preparação dos dados | Criação de arquivos de usuários, senhas comuns e wordlists. |
| Autenticação web | Tentativas automatizadas em formulários de login. |
| Medusa | Simulação de combinações de acesso e limitações da ferramenta. |
| SMB | Enumeração de usuários, password spraying e cenário corporativo mal configurado. |
| Validação | Uso do smbclient para testar o acesso no laboratório. |

O Medusa e os cenários de autenticação são o eixo desta documentação. As demais ferramentas fazem parte do conteúdo apresentado ao longo do curso.

## 3. Conceitos fundamentais

| Técnica | Característica | Diferença principal |
| --- | --- | --- |
| Força bruta exaustiva | Percorre as combinações de um espaço de possibilidades definido. | Não depende apenas de uma lista de palavras prováveis. |
| Ataque de dicionário | Utiliza candidatos organizados em uma wordlist. | Seu alcance depende do conteúdo da lista. |
| Password spraying | Utiliza uma ou poucas senhas candidatas contra várias contas. | Distribui as tentativas entre usuários. |
| Credential stuffing | Reutiliza pares de usuário e senha obtidos em vazamentos. | Explora a reutilização de credenciais entre serviços. |

Um ponto importante do aprendizado foi perceber que essas técnicas não são equivalentes. Usar uma lista de senhas não significa testar todas as combinações possíveis, e distribuir uma mesma senha entre várias contas não é o mesmo que reutilizar pares de credenciais vazadas.

Nos testes de autenticação online, cada tentativa depende de uma resposta do serviço. Por isso, políticas de bloqueio, limitação de tentativas e monitoramento influenciam o comportamento do cenário.

Referências: [OWASP — Blocking Brute Force Attacks](https://owasp.org/www-community/controls/Blocking_Brute_Force_Attacks) e [Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html).

## 4. Ambiente de laboratório

As práticas acompanhadas nas aulas utilizaram Kali Linux e Metasploitable 2 como base para estudar autenticação em serviços vulneráveis.

| Componente | Finalidade |
| --- | --- |
| Kali Linux | Ambiente com as ferramentas de segurança utilizadas nas atividades. |
| Metasploitable 2 | Máquina vulnerável utilizada como alvo didático. |
| DVWA | Aplicação vulnerável voltada ao estudo de segurança web. |
| Medusa | Automação de tentativas de autenticação nos cenários de laboratório. |
| smbclient | Cliente para interação com serviços e compartilhamentos SMB. |

Antes das tentativas de autenticação, a comunicação com a máquina vulnerável foi parte da preparação trabalhada nas aulas. Essa etapa ajuda a separar problemas de conectividade de problemas de autenticação.

### Isolamento da rede

O desafio orienta o uso de VMs em uma rede de laboratório. No VirtualBox, **host-only** e **rede interna** são modos distintos:

| Modo | Comunicação |
| --- | --- |
| Host-only | Entre as VMs e o computador hospedeiro. |
| Rede interna | Entre as VMs participantes, sem comunicação direta com o hospedeiro por essa rede. |

O isolamento precisa considerar todos os adaptadores e eventuais regras de encaminhamento. Um ambiente deliberadamente vulnerável deve permanecer restrito ao laboratório autorizado.

Referência: [Oracle VirtualBox — Virtual Networking](https://docs.oracle.com/en/virtualization/virtualbox/7.1/user/networkingdetails.html).

## 5. Organização de usuários e wordlists

Durante as atividades, trabalhei com a criação de arquivos de usuários e senhas de teste, conforme os exemplos das aulas. A separação desses arquivos facilita entender quais dados são fornecidos à ferramenta e como eles participam das tentativas de autenticação.

A principal observação é que uma wordlist representa um conjunto limitado de candidatos. Uma lista maior não garante sucesso: a senha correta precisa estar entre os candidatos, e o serviço precisa aceitar a tentativa nas condições utilizadas.

Para um laboratório didático, listas pequenas ajudam a acompanhar o processo e interpretar cada etapa. Credenciais pessoais e dados reais de terceiros não são necessários para esse aprendizado.

## 6. Comandos utilizados no laboratório

O endereço utilizado nos comandos foi `192.168.56.101`, correspondente à máquina alvo do laboratório. Os comandos abaixo foram recuperados das anotações das atividades. A apresentação segue a ordem das etapas para facilitar a leitura.

### Verificação de conectividade

```bash
ping -c 3 192.168.56.101
```

O comando envia três solicitações ICMP para verificar a comunicação com o alvo. A ausência de resposta também pode decorrer de filtragem de ICMP, por isso não deve ser interpretada isoladamente.

### Identificação dos serviços

```bash
nmap -sV -p 21,22,80,445,139 192.168.56.101
```

A opção `-sV` solicita a identificação de serviços e versões. A opção `-p` delimita as portas verificadas.

| Porta TCP | Serviço habitualmente associado |
| --- | --- |
| 21 | FTP |
| 22 | SSH |
| 80 | HTTP |
| 445 | SMB diretamente sobre TCP |
| 139 | Serviço de sessão NetBIOS, associado a SMB sobre NetBIOS |

A seleção dessas portas define o escopo da verificação; não significa, por si só, que todas estavam abertas ou que esses serviços foram identificados.

### Criação das listas de teste

```bash
echo -e 'user\nmsfadmin\nadmin\nroot' > users.txt
echo -e '123456\npassword\nqwerty\nmsfadmin' > pass.txt
```

No Bash, `echo -e` interpreta `\n` como quebra de linha. O operador `>` grava o conteúdo no arquivo e substitui um conteúdo anterior, caso exista.

A lista de usuários contém quatro nomes, e a lista de senhas contém quatro candidatos. Esses mesmos conteúdos acompanham o repositório nos arquivos [users.txt](users.txt) e [pass.txt](pass.txt).

### Conexão manual ao FTP

```bash
ftp 192.168.56.101
```

O cliente FTP inicia uma conexão interativa com o serviço. A aceitação de usuário e senha é uma etapa posterior à abertura da conexão.

### Tentativas de autenticação FTP com Medusa

```bash
medusa -h 192.168.56.101 -U users.txt -P pass.txt -M ftp -t 6
```

| Opção | Finalidade |
| --- | --- |
| `-h` | Indicar o endereço do alvo. |
| `-U` | Informar o arquivo de usuários. |
| `-P` | Informar o arquivo de senhas. |
| `-M ftp` | Selecionar o módulo FTP. |
| `-t 6` | Configurar seis tentativas de login concorrentes. |

Com quatro usuários e quatro senhas, as listas definem 16 pares possíveis. Isso descreve o conjunto de candidatos, não uma contagem de tentativas concluídas. A concorrência também não representa uma taxa fixa de tentativas por segundo.

Esse comando caracteriza uma tentativa de autenticação baseada em dicionário. Ele não demonstra, sozinho, a execução de password spraying em SMB.

### Registro do comando utilizado no formulário web

```bash
medusa -h 192.168.56.101 -U users.txt -P pass.txt -M http \
  -m PAGE:'/dvwa/login.php' \
  -m FORM:'username=^USER^&password=^PASS^&Login=Login' \
  -m 'FAIL=Login failed' -t 6
```

Este trecho registra o comando utilizado durante a atividade web. A intenção dos parâmetros anotados era indicar a página de login, os campos do formulário e uma mensagem associada à falha de autenticação.

A aceitação desses parâmetros e a substituição dos marcadores dependem da implementação do módulo. O trecho deve ser lido como registro da atividade, e não como uma configuração universal para o DVWA. Sessões, tokens e diferenças entre versões também podem afetar o fluxo.

Na formatação acima, a barra invertida está no fim de cada linha continuada, sem espaços depois dela.

### Registro dos resultados

Os comandos recuperados documentam as operações utilizadas. As saídas do terminal e capturas de tela não foram preservadas; por isso, não são apresentados pares de credenciais encontrados, versões detectadas, totais de sucessos ou listagens de compartilhamentos.

## 7. Práticas e aprendizados

### Medusa e autenticação em serviços

Acompanhei o uso do Medusa para simular combinações de acesso no laboratório. A atividade ajudou a entender a relação entre o serviço selecionado, as contas de teste e os candidatos de senha.

O cenário FTP do desafio ilustra o risco de senhas previsíveis em um serviço que permite tentativas repetidas. Também reforça a necessidade de interpretar as mensagens: falha de conexão, incompatibilidade do módulo e rejeição de credencial são situações diferentes.

A documentação do Medusa descreve uma arquitetura modular, entradas individuais ou em arquivos e controle de concorrência. Esses recursos dependem das características do serviço e do módulo utilizado.

**Aprendizado:** automatizar tentativas não elimina a necessidade de compreender o protocolo e analisar as respostas.

Referência: [Kali Linux — Medusa](https://www.kali.org/tools/medusa/).

### Formulários de login web e DVWA

Executei, acompanhando as aulas, as atividades de tentativas automatizadas em formulários de login web. O DVWA contextualiza esse tipo de exercício no desafio por ser uma aplicação desenvolvida para aprendizado de segurança.

Uma autenticação web envolve mais do que os campos de usuário e senha. Sessões, cookies, campos variáveis e mensagens da aplicação influenciam a interpretação do fluxo. O login inicial do DVWA também precisa ser distinguido da página de exercício de força bruta.

**Aprendizado:** uma resposta HTTP 200 não comprova acesso autenticado, pois a página retornada pode apresentar uma mensagem de falha.

Referência: [DVWA — repositório oficial](https://github.com/digininja/DVWA).

### Enumeração SMB e password spraying

Nas aulas, foram abordadas a enumeração SMB, a organização de listas de usuários e o password spraying em um cenário corporativo mal configurado.

A relação entre as etapas é importante: identificar nomes de contas reduz a incerteza sobre os usuários existentes, mas não revela automaticamente suas senhas. Já o password spraying distribui candidatos de senha entre diferentes contas.

O uso do smbclient fez parte da etapa de teste de acesso trabalhada nas aulas. Essa etapa conecta o estudo da autenticação à interação com o serviço SMB.

**Aprendizado:** autenticação e autorização são verificações diferentes. Uma credencial aceita não significa permissão para acessar todos os compartilhamentos ou arquivos.

### Limitações das ferramentas

A aula extra destacou a importância de reconhecer limitações do Medusa e interpretar o contexto do teste. Compatibilidade com o serviço, versão do protocolo, disponibilidade da rede e controles de autenticação podem afetar as tentativas.

Uma mensagem de erro não deve ser interpretada automaticamente como senha incorreta. Da mesma forma, a saída de uma ferramenta precisa ser relacionada ao comportamento do serviço.

## 8. Medidas de prevenção

As recomendações abaixo decorrem da análise dos cenários e não representam configurações aplicadas ou medidas de eficácia obtidas no laboratório.

| Cenário | Medidas recomendadas |
| --- | --- |
| FTP | Restringir a exposição, remover contas desnecessárias, monitorar falhas e avaliar alternativas como SFTP com autenticação por chave. |
| Login web | Limitar tentativas, aplicar atrasos progressivos, utilizar MFA quando disponível e evitar mensagens que revelem a existência de contas. |
| SMB | Restringir acesso às redes necessárias, revisar permissões e reduzir a divulgação de contas e o acesso anônimo. |
| Password spraying | Correlacionar falhas entre vários usuários, além de acompanhar tentativas por conta e por origem. |
| Reutilização de senhas | Utilizar senhas exclusivas por serviço e gerenciadores de senhas. |

O bloqueio de contas exige cuidado: pode interromper tentativas, mas também ser abusado para impedir o acesso de usuários legítimos. CAPTCHA pode complementar outros controles em aplicações web.

Proteger o transporte não substitui a proteção da autenticação. SFTP é um protocolo diferente de FTP; sua adoção deve considerar também a forma de autenticar e controlar o acesso.

Referência: [OWASP — Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html).

## 9. Conclusão

As atividades realizadas durante as aulas ajudaram a relacionar conceitos de autenticação ao uso de ferramentas em um ambiente vulnerável. A preparação da comunicação, a organização das listas e a interpretação das respostas são partes importantes do processo.

O principal aprendizado foi compreender que senhas previsíveis ou reutilizadas, exposição desnecessária de serviços e ausência de controles de tentativas podem se combinar e ampliar o risco de acesso indevido.

Documentar essa experiência também reforçou a importância de distinguir as técnicas estudadas e relacionar cada cenário às medidas de prevenção, detecção e controle de acesso apropriadas.

## 10. Referências

- [Material do desafio DIO — Medusa e Kali Linux](https://hermes.dio.me/files/assets/2dd3d3ad-b7e5-4325-8d1d-ddd8e7205fea.pdf).
- [Kali Linux — Medusa](https://www.kali.org/tools/medusa/).
- [DVWA — repositório oficial](https://github.com/digininja/DVWA).
- [OWASP — Blocking Brute Force Attacks](https://owasp.org/www-community/controls/Blocking_Brute_Force_Attacks).
- [OWASP — Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html).
- [Oracle VirtualBox — Virtual Networking](https://docs.oracle.com/en/virtualization/virtualbox/7.1/user/networkingdetails.html).
