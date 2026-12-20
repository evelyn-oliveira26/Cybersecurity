# Ransomware e Keylogger: estudo e defesa com Python

Projeto desenvolvido durante o laboratório da DIO **“Simulando um Malware de Captura de Dados Simples em Python e Aprendendo a se Proteger”**.

**Autora:** Evelyn Oliveira

## 1. Sobre o projeto

Neste laboratório, estudei dois tipos de malware: ransomware e keylogger. As práticas utilizaram arquivos e informações fictícias para observar como os dados podem ser alterados, registrados e enviados para outro destino.

O objetivo foi entender esses comportamentos e identificar formas de evitar uma infecção, perceber sinais de atividade suspeita e reduzir os danos caso ela aconteça.

| Prática | O que foi testado | Resultado |
| --- | --- | --- |
| Ransomware | Criptografia e recuperação de arquivos `.txt`. | Os arquivos de teste foram criptografados e restaurados. |
| Keylogger local | Registro de entradas fictícias do teclado. | As entradas apareceram em `log.txt`. |
| Keylogger com e-mail | Envio das informações de teste. | O recebimento do e-mail foi confirmado. |

**Conteúdo:** [Ransomware](#3-ransomware) · [Keylogger](#4-keylogger) · [Medidas de defesa](#6-medidas-de-defesa)

## 2. Ambiente utilizado

- Kali Linux em uma máquina virtual no VirtualBox.
- VS Code para edição dos arquivos Python.
- Arquivos `.txt` com dados e senhas fictícias.

## 3. Ransomware

### O que é?

Ransomware é um tipo de malware que impede o acesso a arquivos ou sistemas e exige um pagamento para liberá-los. Uma forma comum de fazer isso é criptografar os arquivos: o conteúdo continua existindo, mas deixa de ser legível sem a chave necessária para recuperá-lo.

No laboratório, esse comportamento foi representado pela criptografia de arquivos de teste e pela criação de uma mensagem de resgate simulada.

### O que foi utilizado na prática?

| Arquivo | Papel no laboratório |
| --- | --- |
| `ransomware.py` | Criptografa os arquivos de teste e cria a mensagem de resgate. |
| `descriptografar.py` | Recupera o conteúdo dos arquivos com a chave correspondente. |
| Arquivos `.txt` | Contêm os dados e as senhas fictícias usados no teste. |
| `chave.key` | Armazena a chave utilizada pelo Fernet. |
| `LEIA ISSO.txt` | Contém a mensagem de resgate simulada. |

Criei arquivos de texto para representar informações confidenciais. Durante o teste, observei a criação de `chave.key` e a alteração do conteúdo dos arquivos. Depois, a recuperação com o script de descriptografia permitiu acessar novamente o texto original.

### Antes e depois

A tabela abaixo ilustra essa mudança com uma frase fictícia criada para a documentação. Ela não é uma transcrição dos arquivos do laboratório.

| Momento | Conteúdo do arquivo |
| --- | --- |
| Antes da criptografia | `Cliente: Pessoa Exemplo / Senha fictícia: teste123` |
| Depois da criptografia | Conteúdo no formato Fernet, sem o texto original legível. |
| Depois da recuperação | `Cliente: Pessoa Exemplo / Senha fictícia: teste123` |

Esse resultado ajuda a perceber que criptografar um arquivo é diferente de apenas mudar seu nome ou sua extensão: a transformação acontece no conteúdo.

### Como o código está organizado?

| Parte do exemplo | O que faz |
| --- | --- |
| `gerar_chave` e `carregar_chave` | Geram e leem a chave utilizada no exemplo. |
| `encontrar_arquivos` | Identifica os arquivos de teste. |
| `criptografar_arquivo` | Transforma o conteúdo do arquivo em dados criptografados. |
| `criar_mensagem_resgate` | Cria o aviso de resgate simulado. |
| `descriptografar_arquivo` | Recupera o conteúdo com a chave correspondente. |

### Qual criptografia foi utilizada?

O exemplo utiliza **Fernet**, da biblioteca `cryptography`. Ele usa criptografia simétrica, ou seja, a mesma chave secreta permite criptografar e descriptografar os dados.

O Fernet combina **AES-128 no modo CBC**, para criptografar, com **HMAC-SHA256**, para verificar se os dados são autênticos e não foram alterados.

O arquivo `chave.key` armazena a chave em **Base64**. Base64 é uma forma de representar os dados em texto, não uma criptografia adicional.

Referência: [Fernet - documentação oficial](https://cryptography.io/en/latest/fernet/).

### O que aprendi com essa prática?

O teste mostrou como a perda de acesso aos arquivos pode interromper uma atividade, mesmo quando os arquivos continuam no computador. Por isso, a defesa precisa considerar tanto a proteção contra alterações indevidas quanto a possibilidade de recuperar os dados por meio de backups.

## 4. Keylogger

### O que é?

Um keylogger é um programa que registra as teclas digitadas. Quando usado sem autorização, pode coletar senhas, mensagens e outras informações pessoais.

Enquanto o ransomware do laboratório altera os arquivos, o keylogger registra informações durante a digitação. Essa diferença muda o principal risco: em um caso, perder o acesso aos dados; no outro, ter informações expostas.

### Registro em arquivo

O exemplo `keylogger.py` registra as entradas em `log.txt`. Durante o teste, utilizei informações fictícias e confirmei seu registro no arquivo.

Algumas teclas recebem um tratamento específico:

| Entrada | Registro no exemplo local |
| --- | --- |
| Letra, número ou símbolo | O próprio caractere. |
| Espaço | Um espaço. |
| Enter | Uma quebra de linha. |
| Tab | Uma tabulação. |
| Backspace | Um espaço, sem apagar o caractere anterior do log. |
| Esc | Um marcador indicando a tecla. |

Por isso, o conteúdo do log pode ser diferente do texto final de um editor. Ele acompanha as teclas de acordo com o tratamento definido no código, incluindo ações de edição.

### Envio por e-mail

No exemplo `keylogger_email.py`, as entradas são acumuladas em memória e enviadas periodicamente por e-mail. O envio e o recebimento funcionaram no laboratório.

Os endereços e a senha de e-mail na cópia compartilhada foram substituídos por valores fictícios. Credenciais reais e registros com informações pessoais não fazem parte da documentação.

### Diferença entre as versões

| Aspecto | Keylogger local | Keylogger com e-mail |
| --- | --- | --- |
| Exemplo | `keylogger.py` | `keylogger_email.py` |
| Onde os dados ficam inicialmente | No arquivo `log.txt`. | Na memória do programa. |
| Destino | Arquivo local. | Conta de e-mail. |
| Risco demonstrado | Registro de informações digitadas. | Registro e envio das informações para outro destino. |

O envio ilustra a **exfiltração de dados**, que é a retirada de informações de um ambiente sem autorização. Em um incidente real, os dados poderiam continuar no computador e, ainda assim, já estar em posse de outra pessoa.

Os exemplos analisados não incluem inicialização automática, propagação entre computadores ou recursos avançados de ocultação.

### Curiosidade do curso: arquivos `.py` e `.pyw`

Além dos arquivos `.py`, o curso apresentou a extensão `.pyw`. No Windows, ela está associada à execução de programas Python sem abrir uma janela de console, algo usado também em aplicações legítimas com interface gráfica.

Isso não torna o programa invisível: ele continua sendo um processo do sistema e pode ser identificado por ferramentas de monitoramento e proteção. A ausência de uma janela também não permite concluir se um programa é seguro ou malicioso.

Como realizei a prática no Kali Linux, utilizei arquivos `.py`. A parte sobre `.pyw` ficou como um aprendizado sobre o comportamento do Python no Windows, sem reprodução dessa etapa no meu ambiente.

Referência: [Python - particularidades do Windows](https://docs.python.org/pt-br/3.14/tutorial/appendix.html).

## 5. Comparação das práticas

| Questão | Ransomware | Keylogger |
| --- | --- | --- |
| O que acontece com os dados? | O conteúdo dos arquivos é criptografado. | As informações digitadas são registradas. |
| Qual é o principal prejuízo? | Não conseguir acessar os arquivos. | Exposição de informações privadas. |
| O que investigar? | Alterações inesperadas em arquivos e mensagens de resgate. | Processos suspeitos, registros de teclado e envios de dados inesperados. |
| Qual é o foco da defesa? | Impedir alterações indevidas e preparar a recuperação. | Impedir a coleta e o envio não autorizado de informações. |

Esses sinais precisam ser analisados em conjunto com o contexto. Um nome de arquivo, sozinho, não comprova uma infecção.

## 6. Medidas de defesa

As práticas mostram por que a defesa precisa atuar em momentos diferentes: antes de uma infecção, durante sua identificação e na redução dos danos.

**Prevenção** busca diminuir a chance de o problema acontecer. **Mitigação** busca reduzir seus efeitos. Não são a mesma coisa, mas se complementam. Um backup, por exemplo, é preparado antes de um incidente para ajudar a reduzir a perda de dados se ele ocorrer.

### Prevenção

| Medida | Como ajuda |
| --- | --- |
| Manter sistemas e aplicativos atualizados | Corrige falhas que podem ser exploradas. |
| Usar antivírus e ferramentas de proteção | Ajuda a identificar e bloquear arquivos e comportamentos suspeitos. |
| Limitar permissões dos usuários e programas | Reduz a quantidade de arquivos e recursos que um programa pode acessar. |
| Verificar anexos, links e programas antes de abrir | Diminui o risco de executar conteúdo malicioso. |
| Separar o laboratório do ambiente pessoal | Reduz a exposição de arquivos reais durante o estudo. |

### Detecção

Além da prevenção, é importante perceber quando algo foge do esperado. Alterações em vários arquivos, mensagens de resgate, programas desconhecidos e conexões externas inesperadas são sinais que merecem investigação.

Antivírus, registros de atividade e monitoramento de rede ajudam nessa análise. O firewall pode controlar conexões, mas não impede sozinho que um programa altere arquivos ou registre informações localmente.

### Mitigação e recuperação

| Medida | Como reduz os danos |
| --- | --- |
| Manter backups separados e testar a restauração | Permite recuperar arquivos se os originais forem afetados. |
| Isolar um equipamento com suspeita de infecção | Ajuda a limitar a comunicação com outros sistemas e o envio de dados. |
| Proteger as contas afetadas a partir de um dispositivo confiável | Reduz o risco de uso das credenciais que possam ter sido expostas. |
| Preservar registros e buscar análise técnica | Ajuda a identificar o alcance do problema e orientar a recuperação. |

Sincronização em nuvem não substitui automaticamente um backup independente, pois arquivos alterados também podem ser sincronizados. A recuperação deve considerar tanto os dados quanto a verificação do ambiente afetado.

Referência: [CISA - StopRansomware Guide](https://www.cisa.gov/sites/default/files/2025-03/StopRansomware-Guide%20508.pdf).

## 7. Conclusão

O laboratório permitiu observar dois riscos diferentes: perder o acesso aos arquivos e ter informações digitadas registradas e transmitidas. Os testes com dados fictícios ajudaram a entender esses comportamentos sem utilizar informações pessoais.

O principal aprendizado foi relacionar cada prática às medidas de defesa. No caso do ransomware, proteger os arquivos e preparar a recuperação são essenciais. No keylogger, o cuidado também envolve impedir a coleta e o envio das informações. Em ambos, prevenção, detecção e mitigação precisam trabalhar juntas.

## 8. Referências

- Enunciado e exemplos apresentados nas aulas do desafio DIO.
- [Python - documentação oficial](https://docs.python.org/3/).
- [Python - particularidades do Windows](https://docs.python.org/pt-br/3.14/tutorial/appendix.html).
- [Cryptography - Fernet](https://cryptography.io/en/latest/fernet/).
- [MITRE ATT&CK - Keylogging](https://attack.mitre.org/techniques/T1056/001/).
- [CISA - StopRansomware Guide](https://www.cisa.gov/sites/default/files/2025-03/StopRansomware-Guide%20508.pdf).
