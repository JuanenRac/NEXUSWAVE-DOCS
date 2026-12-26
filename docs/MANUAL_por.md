# Manual de utilização e instalação do NEXUSWAVE

[English](MANUAL.md) | [Español](MANUAL_spa.md) | [Deutsch](MANUAL_deu.md) | [Français](MANUAL_fra.md) | [Italiano](MANUAL_ita.md) | [日本語](MANUAL_jpn.md) | [简体中文](MANUAL_zho.md) | **Português**

## Antes de começar

* Este manual descreve o ramo `main` dos repositórios depois da versão 0.0.2. **Grande parte não está em nenhuma versão publicada**: os pacotes 0.0.2 são anteriores (o pacote 0.0.2 do servidor não serve para o instalador), pelo que se compila a partir do código.
* **Pouco foi experimentado em hardware real**: em bancada, o firmware do ecrã arranca e mostra as suas páginas, e o servidor e o Studio funcionam num Raspberry Pi Compute Module 5; não foi experimentada nenhuma placa de nó nem nenhum emissor. Os dados de rádio que se veem hoje são simulados.
* O NEXUSWAVE trabalha com o sinal MPX em banda base. Não gera nem amplifica RF. As proteções críticas são físicas ou estão num controlador independente, e nenhum papel nem ordem as anula.

## O que se pode usar hoje

| Peça | O que faz hoje |
|---|---|
| NEXUSWAVE-SERVER | guarda nós, alarmes, ordens e contas; API HTTP e WebSocket |
| NEXUSWAVE-STUDIO | consola web: nós, alarmes, cadeia de áudio, contas, atualizações, sistema |
| NEXUSWAVE-MONITORING | um programa que gera alarmes a partir das leituras dos nós |
| Firmware dos nós (ESP32-P4-ETH) | rede, definições pela porta série e atualizações assinadas; a função de cada nó não corre na placa (o NODE-IP-MPX calcula a sua cadeia de áudio e descarta-a) |
| NEXUSWAVE-HMI-LOCAL | estado, alarmes e, se ativadas, ações do operador num ecrã de 7 polegadas; não executado na placa |
| NEXUSWAVE-HMI-NETWORK | o mesmo num painel autónomo de 10,1 polegadas pela rede; não executado na placa |
| NEXUSWAVE-ANDROID | aplicação do telemóvel: estado, alarmes, cadeias e ordens confirmadas; sem versão publicada, compila-se |
| NEXUSWAVE-IOS | aplicação para iPhone, adaptação da do telemóvel: estado, alarmes, cadeias e ordens confirmadas; compila-se a partir do código, não experimentada num iPhone |
| NEXUSWAVE-WATCH-ANDROID | estado, alarmes, cadeias e RDS; confirma alarmes após uma confirmação; sem release, compilada a partir do código |
| NEXUSWAVE-AUDIO-DSP | bibliotecas: MPX, RDS e um processador de áudio para radiodifusão; sem interface própria |

## Experimentar num só computador

São precisos o git e o Node.js 22 ou posterior. Clone o NEXUSWAVE-SERVER e o NEXUSWAVE-STUDIO lado a lado.

1. Arranque o servidor com dados de cadeia inventados. Os dois tokens são sequências suas com 24 caracteres ou mais, diferentes entre si. Linux ou macOS:

   ```bash
   cd NEXUSWAVE-SERVER
   npm ci && npm run build
   NEXUSWAVE_SIMULATE_CHAIN=1 NEXUSWAVE_DATA_DIR=../nexuswave-data \
   NEXUSWAVE_ADMIN_TOKEN=<o-seu-token-de-administrador> NEXUSWAVE_INGEST_TOKEN=<o-seu-token-de-envio> npm start
   ```

   No PowerShell do Windows defina primeiro cada variável (`$env:NEXUSWAVE_SIMULATE_CHAIN="1"`, etc.) e depois execute `npm start`. O servidor responde em `http://127.0.0.1:18190`, apenas neste computador. Lê as definições do ambiente; o `.env.example` enumera-as todas.

2. Num segundo terminal arranque o Studio e abra `http://127.0.0.1:5188`:

   ```bash
   cd NEXUSWAVE-STUDIO
   npm ci && npm run dev
   ```

3. Para ver nós na lista, clone o NEXUSWAVE-TEST (Python 3.11 ou posterior) e envie batimentos simulados, com o mesmo token de envio em `NEXUSWAVE_INGEST_TOKEN`:

   ```bash
   cd NEXUSWAVE-TEST
   python -m pip install .
   python -m nexuswave_test.drive sim-1 sim-2 --count 100 --interval 5
   ```

## Instalar numa máquina Linux

Para uma máquina com systemd que fique ligada. Experimentado em máquinas descartáveis do GitHub Actions, não em hardware arm64 real. São precisos o Node.js 22 ou posterior com npm, `openssl`, `tar` e acesso ao registo do npm.

1. Crie os dois pacotes a partir de `main`, com a versão indicada em `nexuswave.project.json` (aqui 0.0.2):

   ```bash
   cd NEXUSWAVE-SERVER && npm ci && npm run build
   tar -czf nexuswave-server-0.0.2.tgz dist package.json package-lock.json LICENSE
   cd ../NEXUSWAVE-STUDIO && npm ci && npm run build
   tar -czf nexuswave-studio-0.0.2.tgz dist nginx LICENSE
   ```

2. Veja o que o instalador faria. Não altera nada:

   ```bash
   cd ../NEXUSWAVE-SERVER
   ./deploy/install.sh --plan --lan --server nexuswave-server-0.0.2.tgz --studio ../NEXUSWAVE-STUDIO/nexuswave-studio-0.0.2.tgz
   ```

3. Instale com a mesma linha, sem `--plan` e com `sudo` antes. Avisa que não há `SHA256SUMS`, porque os pacotes foram criados por si.

Sem `--lan`, o Studio só responde na própria máquina. O instalador não mexe na firewall: abra o porto TCP 18543 se tiver uma. No fim mostra o endereço e a impressão digital SHA-256 do certificado que criou; compare-a com a que o navegador mostra antes de o aceitar.

Os programas ficam em `/opt/nexuswave`, os dados em `/var/lib/nexuswave` e as definições em `/opt/nexuswave/etc`. Os serviços são `nexuswave-server`, `nexuswave-web` e `nexuswave-maintenance`. Para ver o que aconteceu: `journalctl -u nexuswave-server -u nexuswave-web`. Como remover: `docs/DEPLOY.md` do servidor.

## Contas e papéis

Não existe nenhuma conta por omissão. Uma instalação exige iniciar sessão para ler.

1. Obtenha o token de administrador: `sudo grep ADMIN_TOKEN /opt/nexuswave/etc/server.env` (no seu próprio computador é o que escolheu).
2. No Studio abra **Contas**, use o campo do token de administrador e crie a primeira conta, que tem de ser de administrador. As palavras-passe têm de 12 a 128 caracteres.
3. Inicie sessão. Cada pessoa pode ativar um **segundo fator** (desligado por omissão) com uma aplicação de autenticação, e deve guardar os dez códigos de recuperação, mostrados uma única vez.

| Papel | Lê | Confirma alarmes, envia ordens | Registo de auditoria, painel do sistema, procurar atualizações | Contas, instalar atualizações, cópia |
|---|---|---|---|---|
| administrador | sim | sim | sim | sim |
| técnico | sim | sim | sim | não |
| operador | sim | sim | não | não |
| observador | sim | não | não | não |

Um operador envia todas as ordens exceto `restart`: só um administrador ou um técnico reinicia um nó. Além disso, o servidor responde no máximo a 300 pedidos por minuto de um mesmo endereço (`NEXUSWAVE_RATE_LIMIT_PER_MINUTE`, `0`: sem limite).

A sessão existe apenas na página: ao recarregar termina. O token de administrador continua válido e é a forma de voltar a entrar se se perder uma palavra-passe ou um segundo fator.

## Usar o Studio

O idioma escolhe-se no topo (oito idiomas), ao lado do tema de cores.

* **Resumo**: todos os nós de que o servidor tem notícia, ligados ou desligados.
* **Alarmes**: os ativos, os piores primeiro, com o que fazer, e o histórico.
* **Cadeia de áudio**: nível, desvio do relógio, pacotes recebidos e perdidos, limitador de picos e RDS de cada nó. Os valores marcados como simulados não foram medidos. Os nós reais só chegam a esta vista através de um broker MQTT (`NEXUSWAVE_MQTT_URL`), e nenhum firmware de nó publica ainda nele.
* **Contas**, **Atualizações**, **Sistema** e **Ajuda e acerca de**.
* **RDS**: verifica as definições RDS de uma estação, guarda-as num ficheiro e volta a abri-lo. Um operador, técnico ou administrador com sessão pode também enviá-las a um nó RDS através do servidor, depois de escolher o nó e confirmar; a resposta do nó aparece com as ordens aos nós. O envio não foi experimentado com um nó real; o NEXUSWAVE-NODE-RDS descreve as definições em `docs/RDS.md`, e a subportadora ainda não é gerada no seu chip.

No Studio, um administrador, técnico ou operador com sessão iniciada pode identificar um nó e parar um transmissor (reiniciar só é oferecido a administradores e técnicos). O Studio nunca arranca um transmissor.

## Alarmes

O servidor guarda os alarmes que lhe são enviados; ele próprio não mede nada. **Confirmar um alarme não o apaga**: mantém-se ativo até quem o gerou indicar que terminou.

O NEXUSWAVE-MONITORING gera-os: silêncio, nível, desvio de frequência, piloto estéreo, injeção de RDS, temperatura, buffer, perda de pacotes, desvio do relógio e falta de dados. Os limites estão no seu `config/service.json`; são valores de partida para a simulação, não comparados com nenhum instrumento.

```bash
cd NEXUSWAVE-MONITORING
python -m pip install -e .
NEXUSWAVE_INGEST_TOKEN=<o-seu-token-de-envio> python -m nexuswave_monitoring serve --server http://127.0.0.1:18190 --chain
```

Recebe as leituras pela entrada padrão (uma mensagem por linha) e, com `--chain`, pela cadeia de áudio do servidor. Com um servidor que pede token de leitura, defina também `NEXUSWAVE_READ_TOKEN`. `--dry-run` apenas mostra. Pode produzir uma falha inventada com o `monitor_sim` do NEXUSWAVE-NODE-MONITOR (CMake e um compilador C++17):

```bash
cmake -S . -B build && cmake --build build
build/tests/monitor_sim silence 90 0 --live | python -m nexuswave_monitoring serve --dry-run
```

## Ordens aos nós

Apenas pela API (`POST /api/v1/nodes/{node_id}/commands`), com uma conta com sessão iniciada ou o token de administrador, e com um broker MQTT configurado. As ordens são `identify`, `restart`, `transmitter.start` e `transmitter.stop`. `transmitter.start` liga a RF e exige `"confirm": true`. O servidor nunca envia uma ordem por iniciativa própria.

**Nenhum firmware de nó recebe ordens ainda**, pelo que com placas reais uma ordem termina em `timed_out`. Isso significa que o servidor não sabe o que aconteceu, não que nada aconteceu. O nó de controlo do emissor tem a lógica de resposta apenas como software num PC, sobre uma sequência de arranque simulada; ligar exige ainda uma permissão local desligada por omissão.

## Cópia, atualizações e diagnóstico

* **Cópia** (administrador): contas e lista de nós, cifradas com uma frase-passe de 12 caracteres ou mais que não é guardada em lado nenhum. Não inclui os alarmes, o registo de auditoria nem o `server.env`: copie-os à parte. Um restauro termina todas as sessões.
* **Atualizações**: a partir das versões publicadas no GitHub ou de um ficheiro assinado, ambas **desligadas** até serem ativadas em `server.env` e `maintenance.env` (`docs/UPDATES.md` do servidor). Um pacote sem assinatura válida da chave definida na máquina é recusado; se a versão nova não responder, volta-se à anterior.
* **Sistema** (administrador ou técnico): estado, registo do servidor e um ficheiro de diagnóstico sem segredos nem endereços (indica os nós). O botão de reinício só aparece com `NEXUSWAVE_RESTART=1`.

## Nós

Os cinco nós (IP-MPX, RDS, AUDIO-PROCESSOR, MONITOR, TRANSMITTER-CONTROL) têm firmware para a **Waveshare ESP32-P4-ETH**. Nada dele correu numa placa. O `docs/FLASHING.md` de cada repositório tem os passos: obtenha as imagens do fluxo `Firmware build (manual)`, verifique `SHA256SUMS`, descubra a revisão do chip com o `esptool`, grave a imagem `-complete.bin` no endereço 0, abra a porta série a 115200 baud e escreva `help`, `set`, `status` e `reboot`. A rede usa DHCP salvo se for definido um endereço fixo. As atualizações pela rede estão desligadas por omissão.

Um nó não se anuncia ao servidor: não aparecerá no Studio. O NODE-IP-MPX pode abrir uma entrada de áudio RTP (UDP 5004, desligada por omissão), mas da placa não sai áudio nem RF.

## Ecrã, telemóvel e relógio

* **Ecrã** (Guition JC1060P470C): Lê do servidor, por HTTP sem cifra, a cadeia de áudio, os nós e os alarmes; só lê enquanto as ações do operador não forem ativadas. Compile com o fluxo `Firmware check` e siga `docs/SCREEN.md`; guarde antes uma cópia da memória flash. As definições, com a palavra-passe do Wi-Fi e o token, são guardadas sem cifra. O servidor de uma instalação só aceita HTTP sem cifra na própria máquina, pelo que, tal como fica instalado, um ecrã na rede não consegue alcançá-lo. A sessão do operador termina após 15 minutos sem tocar no ecrã (ajusta-se no ecrã; 0: nunca) e ao papel de operador não é oferecido reiniciar um nó.
* **Telemóvel** (Android 8 ou posterior): compile com `./gradlew assembleDebug` (SDK do Android e JDK 21) e instale o APK. Introduza o endereço HTTPS (porto 18543) e a impressão digital do certificado e inicie sessão. Mostra a ligação, os nós, os alarmes, o áudio e o RDS e as cadeias principal e de reserva; os papéis autorizados confirmam alarmes, dão ordens, procuram e instalam atualizações e guardam uma cópia. Uma emissão só arranca se a permitir na página de ordens e a confirmar.
* **Relógio**: compile com `./gradlew -PnexuswaveWear :wear:assembleDebug` e instale o APK. Liga-se por HTTPS (porta 18543) depois de comparar a impressão digital do certificado, inicia sessão ou recebe a sessão enviada pelo telemóvel. Mostra os nós, os níveis de áudio e o RDS, os alarmes e as cadeias, e confirma um alarme após uma confirmação se o papel o permitir; não envia ordens a nós nem a cadeias. Não foi executada num relógio.

## Atualizador e ferramentas

* **NEXUSWAVE-UPDATER** instala e atualiza os repositórios num computador (Python). Execute uma vez `build.bat` ou `./build.sh` e depois `run-gui.vbs` ou `./run.sh`; num terminal, `run.bat --cli status`. Só atualiza o que pedir.
* **NEXUSWAVE-TOOLS**: depois de `python -m pip install .`, `python -m nexuswave_tools server` diz se um servidor responde e que nós estão ligados.

## Processador de áudio

O NEXUSWAVE-AUDIO-DSP tem um processador de áudio por software: ganho de entrada, controlo automático de ganho, compressor de três bandas e limitador de picos com antecipação, com medidores e os perfis `safe` (por omissão, só o limitador), `speech` e `music`. O NODE-AUDIO-PROCESSOR coloca-o depois da escolha entre uma fonte principal e uma de reserva. Hoje só funciona em programas num PC com sinais inventados: a placa não processa áudio. Definições: `docs/PROCESSOR.md` do AUDIO-DSP.

## Portos e problemas

| Porto | Uso |
|---|---|
| 18190 | servidor, HTTP sem cifra, por omissão só na própria máquina |
| 18543 | HTTPS de uma instalação (Studio e API) |
| 5188 | Studio em desenvolvimento |

| O que vê | O que verificar |
|---|---|
| O servidor não arranca | uma definição com valor errado ou um ficheiro de dados ilegível; as últimas linhas dizem qual |
| O Studio diz que o servidor não responde | se o servidor está a correr e em que porto |
| O Studio pede um token ou início de sessão | o servidor exige-o para ler |
| Demasiadas tentativas (429) | espere um minuto |
| O servidor recusa escutar na rede | defina um token de leitura, ou `NEXUSWAVE_ALLOW_OPEN_READ=1` se aceitar a leitura aberta |
| Não há nenhum alarme | ninguém os envia: execute o NEXUSWAVE-MONITORING |
| Uma ordem responde `no_broker` | defina `NEXUSWAVE_MQTT_URL` |

Sem HTTPS, as palavras-passe e os tokens viajam sem cifra. Nunca os coloque num repositório. Mais detalhes (em inglês): [instalação](INSTALL.md), [portos e definições](CONFIGURATION.md) e [base de segurança](SECURITY_BASELINE.md).
