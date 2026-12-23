"""NEXUSWAVE - what the repositories do today, in eight languages.

Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>. GPL-3.0-or-later.
Order of the languages: en, spa, deu, fra, ita, jpn, zho, por.

The repositories that go beyond the skeleton but are not finished get a sentence added to their overview (EXTRA_TODAY),
a state line that says so (PARTIAL_HONESTY) and two state rows (PARTIAL_STATUS_ROWS).
"""

# A sentence added after the overview of each repository.
EXTRA_TODAY = {
    "AUDIO-DSP": [
        "It also holds the model of the audio chain status that a node publishes, with its JSON text, checked against the server contract.",
        "También tiene el modelo del estado de la cadena de audio que publica un nodo, con su texto JSON, comprobado contra el contrato del servidor.",
        "Außerdem enthält es das Modell des Zustands der Audiokette, den ein Knoten veröffentlicht, mit seinem JSON-Text, geprüft gegen den Vertrag des Servers.",
        "Il contient aussi le modèle de l'état de la chaîne audio qu'un nœud publie, avec son texte JSON, vérifié par rapport au contrat du serveur.",
        "Contiene anche il modello dello stato della catena audio che un nodo pubblica, con il suo testo JSON, verificato rispetto al contratto del server.",
        "ノードが公開するオーディオチェーンの状態のモデルとそのJSONテキストも含み、サーバーの契約と照合して確認しています。",
        "还包含节点发布的音频链状态模型及其 JSON 文本，并已对照服务器契约进行检查。",
        "Tem ainda o modelo do estado da cadeia de áudio que um nó publica, com o seu texto JSON, verificado contra o contrato do servidor.",
    ],
    "NODE-IP-MPX": [
        "Today it has, tried only in simulation on a PC: the decoder of RTP audio packets (L16 and L24), the audio input from the network with a buffer that follows the clock drift, a locked copy of the AUDIO-DSP library, and the publisher of the audio chain status over MQTT, with the real state of the peak limiter and the measured level.",
        "Hoy tiene, probado solo en simulación en un PC: el decodificador de paquetes de audio RTP (L16 y L24), la entrada de audio de red con un búfer que sigue la deriva del reloj, una copia bloqueada de la librería AUDIO-DSP y el publicador del estado de la cadena de audio por MQTT, con el estado real del limitador de picos y el nivel medido.",
        "Heute gibt es, nur in der Simulation am PC erprobt: den Decoder für RTP-Audiopakete (L16 und L24), den Audioeingang aus dem Netzwerk mit einem Puffer, der der Taktabweichung folgt, eine gesperrte Kopie der Bibliothek AUDIO-DSP und den Herausgeber des Zustands der Audiokette über MQTT, mit dem tatsächlichen Zustand des Spitzenbegrenzers und dem gemessenen Pegel.",
        "Aujourd'hui il y a, essayé uniquement en simulation sur PC : le décodeur de paquets audio RTP (L16 et L24), l'entrée audio réseau avec un tampon qui suit la dérive d'horloge, une copie verrouillée de la bibliothèque AUDIO-DSP et le publicateur de l'état de la chaîne audio par MQTT, avec l'état réel du limiteur de crêtes et le niveau mesuré.",
        "Oggi ci sono, provati solo in simulazione su PC: il decodificatore dei pacchetti audio RTP (L16 e L24), l'ingresso audio di rete con un buffer che segue la deriva del clock, una copia bloccata della libreria AUDIO-DSP e il publisher dello stato della catena audio via MQTT, con lo stato reale del limitatore di picco e il livello misurato.",
        "現在あるもの（PC上のシミュレーションでのみ確認）: RTP音声パケット（L16とL24）のデコーダー、クロックのずれに追従するバッファを備えたネットワーク音声入力、AUDIO-DSPライブラリのロック付きコピー、そしてピークリミッターの実際の状態と測定レベルを含むオーディオチェーン状態のMQTT送信部。",
        "目前已有（仅在 PC 仿真中验证）：RTP 音频包（L16 与 L24）解码器、带时钟漂移跟随缓冲的网络音频输入、AUDIO-DSP 库的锁定副本，以及通过 MQTT 发布音频链状态的发布器（含峰值限幅器的真实状态和实测电平）。",
        "Hoje tem, experimentado apenas em simulação num PC: o descodificador de pacotes de áudio RTP (L16 e L24), a entrada de áudio de rede com um buffer que acompanha o desvio do relógio, uma cópia bloqueada da biblioteca AUDIO-DSP e o publicador do estado da cadeia de áudio por MQTT, com o estado real do limitador de picos e o nível medido.",
    ],
    "API": [
        "It describes the audio chain: the route GET /api/v1/chain in the server contract and the MQTT topic nexuswave/{nodeId}/chain (QoS 1, retained, one message per period) in the AsyncAPI file, with their schemas.",
        "Describe la cadena de audio: la ruta GET /api/v1/chain en el contrato del servidor y el topic MQTT nexuswave/{nodeId}/chain (QoS 1, retenido, un mensaje por periodo) en el fichero AsyncAPI, con sus esquemas.",
        "Es beschreibt die Audiokette: die Route GET /api/v1/chain im Serververtrag und das MQTT-Topic nexuswave/{nodeId}/chain (QoS 1, retained, eine Nachricht pro Periode) in der AsyncAPI-Datei, mit ihren Schemas.",
        "Il décrit la chaîne audio : la route GET /api/v1/chain dans le contrat du serveur et le topic MQTT nexuswave/{nodeId}/chain (QoS 1, retenu, un message par période) dans le fichier AsyncAPI, avec leurs schémas.",
        "Descrive la catena audio: la rotta GET /api/v1/chain nel contratto del server e il topic MQTT nexuswave/{nodeId}/chain (QoS 1, retained, un messaggio per periodo) nel file AsyncAPI, con i relativi schemi.",
        "オーディオチェーンを記述します。サーバー契約のルート GET /api/v1/chain と、AsyncAPIファイルのMQTTトピック nexuswave/{nodeId}/chain（QoS 1、保持、周期ごとに1メッセージ）を、スキーマとともに定義しています。",
        "描述音频链：服务器契约中的路由 GET /api/v1/chain，以及 AsyncAPI 文件中的 MQTT 主题 nexuswave/{nodeId}/chain（QoS 1、保留、每个周期一条消息），并附带相应的模式。",
        "Descreve a cadeia de áudio: a rota GET /api/v1/chain no contrato do servidor e o tópico MQTT nexuswave/{nodeId}/chain (QoS 1, retido, uma mensagem por período) no ficheiro AsyncAPI, com os respetivos esquemas.",
    ],
    "SERVER": [
        "It also serves GET /api/v1/chain, the status of the audio chain of each node, fed by what the nodes publish over MQTT or, on request, by simulated nodes; it was not measured on real equipment.",
        "También sirve GET /api/v1/chain, el estado de la cadena de audio de cada nodo, alimentado por lo que publican los nodos por MQTT o, a petición, por nodos simulados; no se ha medido en equipos reales.",
        "Außerdem liefert er GET /api/v1/chain, den Zustand der Audiokette jedes Knotens, gespeist von dem, was die Knoten über MQTT veröffentlichen, oder auf Wunsch von simulierten Knoten; an echten Geräten wurde nichts gemessen.",
        "Il sert aussi GET /api/v1/chain, l'état de la chaîne audio de chaque nœud, alimenté par ce que les nœuds publient par MQTT ou, sur demande, par des nœuds simulés ; rien n'a été mesuré sur du matériel réel.",
        "Serve anche GET /api/v1/chain, lo stato della catena audio di ogni nodo, alimentato da ciò che i nodi pubblicano via MQTT o, su richiesta, da nodi simulati; non è stato misurato su apparecchi reali.",
        "各ノードのオーディオチェーンの状態を返す GET /api/v1/chain も提供します。ノードがMQTTで公開する内容、または要求時には模擬ノードから供給されます。実機での測定は行っていません。",
        "还提供 GET /api/v1/chain，返回各节点的音频链状态，数据来自节点通过 MQTT 发布的内容，或在需要时来自模拟节点；尚未在真实设备上测量。",
        "Serve também GET /api/v1/chain, o estado da cadeia de áudio de cada nó, alimentado pelo que os nós publicam por MQTT ou, a pedido, por nós simulados; não foi medido em equipamento real.",
    ],
    "STUDIO": [
        "It also has an audio chain view, read from the server at an interval set in a settings file (five seconds by default, never below one second), with the values the server simulates labelled as simulated; its API errors carry the HTTP status and the server code. It has been opened only in a headless browser, to take the pictures below. With a server that asks for a read token, it asks the person for it and keeps it only in the memory of the page.",
        "También tiene una vista de la cadena de audio, leída del servidor con un intervalo fijado en un fichero de ajustes (cinco segundos por defecto, nunca menos de uno), con los valores que simula el servidor marcados como simulados; sus errores de API llevan el estado HTTP y el código del servidor. Solo se ha abierto en un navegador sin ventana, para hacer las capturas de abajo. Con un servidor que pide token de lectura, se lo pide a la persona y lo guarda solo en la memoria de la página.",
        "Außerdem gibt es eine Ansicht der Audiokette, die in einem in einer Einstellungsdatei festgelegten Intervall vom Server gelesen wird (standardmäßig fünf Sekunden, nie unter einer Sekunde); vom Server simulierte Werte sind als simuliert gekennzeichnet, und die API-Fehler tragen den HTTP-Status und den Servercode. Geöffnet wurde sie bisher nur in einem Browser ohne Fenster, für die Bilder unten. Verlangt der Server ein Lese-Token, fragt Studio danach und hält es nur im Speicher der Seite.",
        "Elle propose aussi une vue de la chaîne audio, lue sur le serveur à un intervalle défini dans un fichier de réglages (cinq secondes par défaut, jamais moins d'une), avec les valeurs simulées par le serveur marquées comme simulées ; ses erreurs d'API portent l'état HTTP et le code du serveur. Elle n'a été ouverte que dans un navigateur sans fenêtre, pour les captures ci-dessous. Avec un serveur qui demande un jeton de lecture, il le demande à la personne et ne le garde que dans la mémoire de la page.",
        "Ha anche una vista della catena audio, letta dal server a un intervallo stabilito in un file di impostazioni (cinque secondi per impostazione predefinita, mai meno di uno), con i valori simulati dal server indicati come simulati; i suoi errori API riportano lo stato HTTP e il codice del server. È stata aperta solo in un browser senza finestra, per le immagini qui sotto. Con un server che richiede un token di lettura, lo chiede alla persona e lo tiene solo nella memoria della pagina.",
        "設定ファイルで決めた間隔（既定は5秒、1秒未満にはなりません）でサーバーから読み込むオーディオチェーンの表示もあり、サーバーが模擬した値には「模擬」と表示されます。APIエラーにはHTTPステータスとサーバーのコードが含まれます。ブラウザーでは、下の画像を撮るためにヘッドレスで開いただけです。読み取りトークンを要求するサーバーでは、利用者に入力を求め、ページのメモリーにのみ保持します。",
        "还有音频链视图，按设置文件中设定的间隔从服务器读取（默认五秒，绝不低于一秒），服务器模拟的数值会标注为模拟；API 错误带有 HTTP 状态和服务器错误码。目前仅在无界面浏览器中打开过，用于截取下方图片。若服务器要求读取令牌，它会向使用者索取，并且只保存在页面内存中。",
        "Tem também uma vista da cadeia de áudio, lida do servidor com um intervalo definido num ficheiro de definições (cinco segundos por predefinição, nunca abaixo de um), com os valores simulados pelo servidor marcados como simulados; os seus erros de API trazem o estado HTTP e o código do servidor. Só foi aberta num navegador sem janela, para fazer as capturas abaixo. Com um servidor que pede um token de leitura, pede-o à pessoa e guarda-o apenas na memória da página.",
    ],
    "CORE": [
        "It also has the chain status contract: a schema with accepted and rejected examples, the overall status of a chain (its most severe stage), a builder of chain status messages and a schema version compatibility check, with the rules read from a policy file.",
        "También tiene el contrato del estado de la cadena: un esquema con ejemplos aceptados y rechazados, el estado global de una cadena (su etapa más grave), un constructor de mensajes de estado de cadena y una comprobación de compatibilidad de versión del esquema, con las reglas leídas de un fichero de política.",
        "Außerdem enthält es den Vertrag für den Zustand der Kette: ein Schema mit akzeptierten und abgelehnten Beispielen, den Gesamtzustand einer Kette (ihre kritischste Stufe), einen Erzeuger von Kettenzustandsnachrichten und eine Prüfung der Schemaversion auf Kompatibilität, mit Regeln aus einer Richtliniendatei.",
        "Il contient aussi le contrat de l'état de la chaîne : un schéma avec des exemples acceptés et rejetés, l'état global d'une chaîne (son étage le plus grave), un constructeur de messages d'état de chaîne et une vérification de compatibilité de version du schéma, avec des règles lues dans un fichier de politique.",
        "Contiene anche il contratto dello stato della catena: uno schema con esempi accettati e rifiutati, lo stato complessivo di una catena (il suo stadio più grave), un costruttore di messaggi di stato della catena e un controllo di compatibilità della versione dello schema, con le regole lette da un file di criteri.",
        "チェーン状態の契約も含みます。受理される例と拒否される例を含むスキーマ、チェーン全体の状態（最も深刻な段階）、チェーン状態メッセージの作成部、スキーマのバージョン互換性の確認があり、規則はポリシーファイルから読み込みます。",
        "还包含链状态契约：带有接受与拒绝示例的模式、链的整体状态（取其最严重的环节）、链状态消息的构造器，以及模式版本兼容性检查，规则从策略文件读取。",
        "Tem ainda o contrato do estado da cadeia: um esquema com exemplos aceites e rejeitados, o estado global de uma cadeia (a sua etapa mais grave), um construtor de mensagens de estado da cadeia e uma verificação de compatibilidade da versão do esquema, com as regras lidas de um ficheiro de política.",
    ],
    "MONITORING": [
        "It also has alarm rules over the audio chain status, with one alarm per stage raised from a configurable severity and an optional hysteresis, and a configuration file for the rules, the severity of each status and the history size.",
        "También tiene reglas de alarma sobre el estado de la cadena de audio, con una alarma por etapa que salta desde una gravedad configurable y una histéresis opcional, y un fichero de configuración para las reglas, la gravedad de cada estado y el tamaño del historial.",
        "Außerdem gibt es Alarmregeln über den Zustand der Audiokette, mit einem Alarm je Stufe, der ab einer einstellbaren Schwere ausgelöst wird, und einer optionalen Hysterese, sowie eine Konfigurationsdatei für die Regeln, die Schwere jedes Zustands und die Größe des Verlaufs.",
        "Il propose aussi des règles d'alarme sur l'état de la chaîne audio, avec une alarme par étage déclenchée à partir d'une gravité configurable et une hystérésis facultative, ainsi qu'un fichier de configuration pour les règles, la gravité de chaque état et la taille de l'historique.",
        "Ha anche regole di allarme sullo stato della catena audio, con un allarme per stadio attivato a partire da una gravità configurabile e un'isteresi facoltativa, e un file di configurazione per le regole, la gravità di ogni stato e la dimensione dello storico.",
        "オーディオチェーン状態に対するアラーム規則もあり、段階ごとのアラームを設定可能な重大度から発報し、任意のヒステリシスも使えます。規則、各状態の重大度、履歴の大きさは設定ファイルで指定します。",
        "还包含针对音频链状态的告警规则：每个环节一个告警，从可配置的严重程度起触发，并可选用滞回；规则、各状态的严重程度和历史大小由配置文件设定。",
        "Tem ainda regras de alarme sobre o estado da cadeia de áudio, com um alarme por etapa disparado a partir de uma gravidade configurável e uma histerese opcional, e um ficheiro de configuração para as regras, a gravidade de cada estado e o tamanho do histórico.",
    ],
    "UI": [
        "It also has a chain view component that shows the stages of a signal chain in order with the overall status, each state shown with a symbol and a text and not only with colour, in the eight languages; the order of severity, the symbols and the text keys are read from a configuration file.",
        "También tiene un componente de vista de cadena que muestra las etapas de una cadena de señal en orden con el estado global, cada estado con un símbolo y un texto y no solo con color, en los ocho idiomas; el orden de gravedad, los símbolos y las claves de texto se leen de un fichero de configuración.",
        "Außerdem gibt es eine Komponente für die Kettenansicht, die die Stufen einer Signalkette der Reihe nach mit dem Gesamtzustand zeigt, jeder Zustand mit Symbol und Text und nicht nur mit Farbe, in den acht Sprachen; die Reihenfolge der Schwere, die Symbole und die Textschlüssel stammen aus einer Konfigurationsdatei.",
        "Il propose aussi un composant de vue de chaîne qui montre dans l'ordre les étages d'une chaîne de signal avec l'état global, chaque état avec un symbole et un texte et pas seulement par la couleur, en huit langues ; l'ordre de gravité, les symboles et les clés de texte sont lus dans un fichier de configuration.",
        "Ha anche un componente di vista della catena che mostra in ordine gli stadi di una catena di segnale con lo stato complessivo, ogni stato con un simbolo e un testo e non solo con il colore, nelle otto lingue; l'ordine di gravità, i simboli e le chiavi di testo sono letti da un file di configurazione.",
        "信号チェーンの各段階を順番に、全体の状態とともに表示するチェーン表示コンポーネントもあり、各状態は色だけでなく記号とテキストで示され、8言語に対応します。重大度の順序、記号、テキストのキーは設定ファイルから読み込みます。",
        "还包含链视图组件，按顺序显示信号链的各个环节及整体状态，每种状态不仅用颜色，还用符号和文字表示，支持八种语言；严重程度顺序、符号和文字键从配置文件读取。",
        "Tem ainda um componente de vista da cadeia que mostra por ordem as etapas de uma cadeia de sinal com o estado global, cada estado com um símbolo e um texto e não só com cor, nos oito idiomas; a ordem de gravidade, os símbolos e as chaves de texto são lidos de um ficheiro de configuração.",
    ],
    "TOOLS": [
        "It also has a check command for the consistency of the project manifests of the repositories in a folder (required keys, evidence and maturity levels, boolean hardware flag, version equal to the packaging file), with the rules read from a configuration file.",
        "También tiene un comando de comprobación de la coherencia de los manifiestos de proyecto de los repositorios de una carpeta (claves obligatorias, niveles de evidencia y madurez, indicador de hardware booleano, versión igual a la del fichero de empaquetado), con las reglas leídas de un fichero de configuración.",
        "Außerdem gibt es einen Prüfbefehl für die Konsistenz der Projektmanifeste der Repositorys in einem Ordner (Pflichtschlüssel, Nachweis- und Reifegrade, boolesches Hardware-Kennzeichen, Version gleich der in der Paketierungsdatei), mit Regeln aus einer Konfigurationsdatei.",
        "Il propose aussi une commande de vérification de la cohérence des manifestes de projet des dépôts d'un dossier (clés obligatoires, niveaux de preuve et de maturité, indicateur matériel booléen, version égale à celle du fichier de paquetage), avec des règles lues dans un fichier de configuration.",
        "Ha anche un comando di verifica della coerenza dei manifesti di progetto dei repository di una cartella (chiavi obbligatorie, livelli di evidenza e di maturità, indicatore hardware booleano, versione uguale a quella del file di pacchettizzazione), con le regole lette da un file di configurazione.",
        "フォルダー内のリポジトリのプロジェクトマニフェストの整合性を確認するチェックコマンドもあります（必須キー、証拠と成熟度のレベル、真偽値のハードウェア指定、パッケージファイルと同じバージョン）。規則は設定ファイルから読み込みます。",
        "还包含检查命令，用于核对文件夹中各仓库项目清单的一致性（必填键、证据与成熟度等级、布尔型硬件标志、版本与打包文件一致），规则从配置文件读取。",
        "Tem ainda um comando de verificação da coerência dos manifestos de projeto dos repositórios de uma pasta (chaves obrigatórias, níveis de evidência e de maturidade, indicador de hardware booleano, versão igual à do ficheiro de empacotamento), com as regras lidas de um ficheiro de configuração.",
    ],
    "SDK": [
        "Both clients read GET /api/v1/chain strictly, raise typed errors that carry the server code and build valid message envelopes; tried only against a stand-in server in simulation. Both can send the read token of a server that asks for one and can listen to its event socket (in TypeScript, the token on that socket needs Node.js).",
        "Ambos clientes leen GET /api/v1/chain de forma estricta, lanzan errores tipados con el código del servidor y construyen envolventes de mensaje válidas; probado solo contra un servidor de pruebas en simulación. Ambos pueden enviar el token de lectura a un servidor que lo pida y escuchar su socket de eventos (en TypeScript, el token en ese socket requiere Node.js).",
        "Beide Clients lesen GET /api/v1/chain streng, lösen typisierte Fehler mit dem Servercode aus und erzeugen gültige Nachrichtenumschläge; nur gegen einen Ersatzserver in der Simulation erprobt. Beide können das Lese-Token an einen Server senden, der eines verlangt, und seinen Ereignis-Socket mitlesen (in TypeScript braucht das Token auf diesem Socket Node.js).",
        "Les deux clients lisent GET /api/v1/chain de façon stricte, lèvent des erreurs typées portant le code du serveur et construisent des enveloppes de message valides ; essayé uniquement contre un serveur de substitution en simulation. Les deux peuvent envoyer le jeton de lecture à un serveur qui le demande et écouter son socket d'événements (en TypeScript, le jeton sur ce socket nécessite Node.js).",
        "Entrambi i client leggono GET /api/v1/chain in modo rigoroso, sollevano errori tipizzati con il codice del server e costruiscono buste di messaggio valide; provato solo contro un server sostitutivo in simulazione. Entrambi possono inviare il token di lettura a un server che lo richiede e ascoltare il suo socket degli eventi (in TypeScript, il token su quel socket richiede Node.js).",
        "どちらのクライアントも GET /api/v1/chain を厳密に読み取り、サーバーのコードを含む型付きエラーを発生させ、有効なメッセージエンベロープを作成します。確認は模擬サーバーを使った試験のみです。どちらも、要求するサーバーには読み取りトークンを送り、イベントソケットを受信できます（TypeScript では、このソケットでのトークン送信に Node.js が必要です）。",
        "两个客户端都会严格读取 GET /api/v1/chain，抛出带服务器错误码的类型化错误，并构造有效的消息信封；仅针对仿真中的替身服务器测试过。两个客户端都能向要求读取令牌的服务器发送令牌，并监听其事件套接字（在 TypeScript 中，该套接字上的令牌需要 Node.js）。",
        "Ambos os clientes leem GET /api/v1/chain de forma estrita, geram erros tipados com o código do servidor e constroem envelopes de mensagem válidos; experimentado apenas contra um servidor de substituição em simulação. Ambos podem enviar o token de leitura a um servidor que o peça e ouvir o seu socket de eventos (em TypeScript, o token nesse socket precisa de Node.js).",
    ],
    "FIRMWARE": [
        "Today the portable core has, tried only with host tests: the topic builder, the guard against expired or repeated commands, the health state and a model of the boot sequence and watchdog, which uses no timer or reset line.",
        "Hoy el núcleo portable tiene, probado solo con pruebas en el PC: el constructor de topics, la guarda contra órdenes caducadas o repetidas, el estado de salud y un modelo de la secuencia de arranque y del perro guardián, que no usa ningún temporizador ni línea de reinicio.",
        "Heute hat der portable Kern, nur mit Tests am PC erprobt: den Topic-Bilder, die Abwehr abgelaufener oder wiederholter Befehle, den Gesundheitszustand und ein Modell der Startfolge und des Watchdogs, das weder Timer noch Reset-Leitung nutzt.",
        "Aujourd'hui le cœur portable contient, essayé uniquement avec des tests sur PC : le constructeur de topics, la garde contre les ordres expirés ou répétés, l'état de santé et un modèle de la séquence de démarrage et du chien de garde, qui n'utilise ni minuterie ni ligne de réinitialisation.",
        "Oggi il nucleo portabile contiene, provati solo con test su PC: il costruttore dei topic, la protezione contro comandi scaduti o ripetuti, lo stato di salute e un modello della sequenza di avvio e del watchdog, che non usa timer né linee di reset.",
        "現在、移植可能なコアにはPC上のテストでのみ確認した次のものがあります: トピックの組み立て、期限切れや重複した命令を拒む仕組み、健全性の状態、そしてタイマーやリセット線を使わない起動シーケンスとウォッチドッグのモデル。",
        "目前可移植内核包含（仅在 PC 上测试过）：主题构造器、拒绝过期或重复命令的保护、健康状态，以及启动序列与看门狗的模型（不使用任何定时器或复位线）。",
        "Hoje o núcleo portável tem, experimentado apenas com testes no PC: o construtor de tópicos, a proteção contra ordens expiradas ou repetidas, o estado de saúde e um modelo da sequência de arranque e do watchdog, que não usa temporizador nem linha de reinício.",
    ],
    "HMI-LOCAL": [
        "Today it has a first firmware for a 7-inch ESP32-P4 board: a status screen of the audio chain that only reads the server, settings (eight languages, themes, Wi-Fi and cable, server) and signed updates from GitHub or from a package sent to the screen, both off by default. It is tried with host tests, a screen simulator and compilation; it has not run on the board.",
        "Hoy tiene un primer firmware para una placa ESP32-P4 de 7 pulgadas: una pantalla de estado de la cadena de audio que solo lee el servidor, ajustes (ocho idiomas, temas, Wi-Fi y cable, servidor) y actualizaciones firmadas desde GitHub o desde un paquete enviado a la pantalla, las dos apagadas por defecto. Está probado con pruebas en el PC, un simulador de pantalla y la compilación; no se ha ejecutado en la placa.",
        "Heute gibt es eine erste Firmware für eine 7-Zoll-Platine mit ESP32-P4: eine Zustandsanzeige der Audiokette, die den Server nur liest, Einstellungen (acht Sprachen, Farbschemata, WLAN und Kabel, Server) und signierte Updates von GitHub oder aus einem an den Bildschirm gesendeten Paket, beide ab Werk aus. Erprobt mit Tests am PC, einem Bildschirmsimulator und dem Kompilieren; auf der Platine lief sie nicht.",
        "Aujourd'hui il y a un premier micrologiciel pour une carte ESP32-P4 de 7 pouces : un écran d'état de la chaîne audio qui ne fait que lire le serveur, des réglages (huit langues, thèmes, Wi-Fi et câble, serveur) et des mises à jour signées depuis GitHub ou depuis un paquet envoyé à l'écran, toutes deux désactivées par défaut. Essayé avec des tests sur PC, un simulateur d'écran et la compilation ; il n'a pas tourné sur la carte.",
        "Oggi c'è un primo firmware per una scheda ESP32-P4 da 7 pollici: una schermata di stato della catena audio che legge soltanto il server, impostazioni (otto lingue, temi, Wi-Fi e cavo, server) e aggiornamenti firmati da GitHub o da un pacchetto inviato allo schermo, entrambi spenti in origine. Provato con test su PC, un simulatore di schermo e la compilazione; non è stato eseguito sulla scheda.",
        "現在、7インチのESP32-P4ボード向けの最初のファームウェアがあります: サーバーを読み取るだけの音声チェーン状態画面、設定（8言語、テーマ、Wi-Fiと有線、サーバー）、GitHubまたは画面へ送るパッケージからの署名付き更新（どちらも初期状態はオフ）。PC上のテスト、画面シミュレーター、コンパイルで確認しており、ボード上では動かしていません。",
        "目前已有面向 7 英寸 ESP32-P4 主板的首版固件：只读取服务器的音频链路状态界面、设置（八种语言、主题、Wi-Fi 与有线、服务器），以及来自 GitHub 或发送到屏幕的软件包的签名更新（两者默认关闭）。仅经过 PC 测试、屏幕模拟器和编译验证；尚未在主板上运行。",
        "Hoje tem um primeiro firmware para uma placa ESP32-P4 de 7 polegadas: um ecrã de estado da cadeia de áudio que apenas lê o servidor, definições (oito idiomas, temas, Wi-Fi e cabo, servidor) e atualizações assinadas a partir do GitHub ou de um pacote enviado para o ecrã, ambas desligadas por omissão. Experimentado com testes no PC, um simulador de ecrã e a compilação; não foi executado na placa.",
    ],
    "NETWORK": [
        "Today it has, tried only with host tests: the rule that accepts or refuses a server or broker address, with its command line, and a model of discovery and link state that sends nothing and opens no connection.",
        "Hoy tiene, probado solo con pruebas en el PC: la regla que acepta o rechaza la dirección de un servidor o broker, con su línea de comandos, y un modelo de descubrimiento y estado del enlace que no envía nada ni abre ninguna conexión.",
        "Heute gibt es, nur mit Tests am PC erprobt: die Regel, die eine Server- oder Broker-Adresse annimmt oder ablehnt, mit ihrer Kommandozeile, und ein Modell von Erkennung und Verbindungszustand, das nichts sendet und keine Verbindung öffnet.",
        "Aujourd'hui il y a, essayé uniquement avec des tests sur PC : la règle qui accepte ou refuse l'adresse d'un serveur ou d'un broker, avec sa ligne de commande, et un modèle de découverte et d'état de liaison qui n'envoie rien et n'ouvre aucune connexion.",
        "Oggi ci sono, provati solo con test su PC: la regola che accetta o rifiuta l'indirizzo di un server o broker, con la sua riga di comando, e un modello di rilevamento e stato del collegamento che non invia nulla e non apre connessioni.",
        "現在あるもの（PC上のテストでのみ確認）: サーバーやブローカーのアドレスを受け付けるか拒否する規則とそのコマンドライン、そして何も送信せず接続も開かない探索とリンク状態のモデル。",
        "目前已有（仅在 PC 上测试过）：接受或拒绝服务器与代理地址的规则及其命令行，以及不发送任何内容、不建立任何连接的发现与链路状态模型。",
        "Hoje tem, experimentado apenas com testes no PC: a regra que aceita ou recusa o endereço de um servidor ou broker, com a sua linha de comandos, e um modelo de descoberta e estado da ligação que não envia nada nem abre qualquer ligação.",
    ],
    "NODE-AUDIO-PROCESSOR": [
        "Today it has, tried only with host tests: a silence detector and a selector between a primary and a backup source, fed with levels given by the caller. No audio input is read and AUDIO-DSP is not used yet.",
        "Hoy tiene, probado solo con pruebas en el PC: un detector de silencio y un selector entre fuente principal y de reserva, alimentados con niveles que da quien los llama. No se lee ninguna entrada de audio y aún no usa AUDIO-DSP.",
        "Heute gibt es, nur mit Tests am PC erprobt: einen Stilledetektor und eine Umschaltung zwischen Haupt- und Reservequelle, gespeist mit Pegeln, die der Aufrufer übergibt. Kein Audioeingang wird gelesen, und AUDIO-DSP wird noch nicht verwendet.",
        "Aujourd'hui il y a, essayé uniquement avec des tests sur PC : un détecteur de silence et un sélecteur entre source principale et de secours, alimentés par des niveaux fournis par l'appelant. Aucune entrée audio n'est lue et AUDIO-DSP n'est pas encore utilisé.",
        "Oggi ci sono, provati solo con test su PC: un rilevatore di silenzio e un selettore tra sorgente principale e di riserva, alimentati con livelli forniti dal chiamante. Nessun ingresso audio viene letto e AUDIO-DSP non è ancora usato.",
        "現在あるもの（PC上のテストでのみ確認）: 無音検出器と主系・予備系の音源切替器。レベルは呼び出し側が与えます。音声入力は読み取らず、AUDIO-DSPもまだ使っていません。",
        "目前已有（仅在 PC 上测试过）：静音检测器，以及主用与备用音源之间的切换器，电平由调用方给出。尚未读取任何音频输入，也尚未使用 AUDIO-DSP。",
        "Hoje tem, experimentado apenas com testes no PC: um detetor de silêncio e um seletor entre fonte principal e de reserva, alimentados com níveis dados por quem os chama. Não se lê nenhuma entrada de áudio e o AUDIO-DSP ainda não é usado.",
    ],
    "NODE-MONITOR": [
        "Today it has, tried only with host tests: alarm thresholds for the audio level, the pilot and the RDS read from a settings file, and the status that follows from readings given by the caller. It measures no signal.",
        "Hoy tiene, probado solo con pruebas en el PC: umbrales de alarma del nivel de audio, el piloto y el RDS leídos de un fichero de ajustes, y el estado que resulta de las lecturas que le dan. No mide ninguna señal.",
        "Heute gibt es, nur mit Tests am PC erprobt: Alarmschwellen für Audiopegel, Pilotton und RDS aus einer Einstellungsdatei und den Zustand, der sich aus übergebenen Messwerten ergibt. Es wird kein Signal gemessen.",
        "Aujourd'hui il y a, essayé uniquement avec des tests sur PC : des seuils d'alarme du niveau audio, du pilote et du RDS lus dans un fichier de réglages, et l'état qui découle des relevés fournis. Aucun signal n'est mesuré.",
        "Oggi ci sono, provati solo con test su PC: soglie di allarme per livello audio, pilota e RDS lette da un file di impostazioni e lo stato che risulta dalle letture fornite. Non misura alcun segnale.",
        "現在あるもの（PC上のテストでのみ確認）: 設定ファイルから読み込む音声レベル、パイロット、RDSの警報しきい値と、与えられた読み値から決まる状態。信号の測定は行いません。",
        "目前已有（仅在 PC 上测试过）：从设置文件读取的音频电平、导频和 RDS 告警阈值，以及由给定读数得出的状态。尚未测量任何信号。",
        "Hoje tem, experimentado apenas com testes no PC: limiares de alarme do nível de áudio, do piloto e do RDS lidos de um ficheiro de definições, e o estado que resulta das leituras que lhe são dadas. Não mede qualquer sinal.",
    ],
    "NODE-RDS": [
        "Today it has, tried only with host tests: the three data profiles, its own coder of groups 0A, 2A, 4A, 14A and 14B, a scheduler, and settings with strict validation in a text form that NEXUSWAVE-STUDIO edits. This coder is the node's own, not the engine of AUDIO-DSP, it is not on the chip yet and no receiver has decoded it.",
        "Hoy tiene, probado solo con pruebas en el PC: los tres perfiles de datos, un codificador propio de los grupos 0A, 2A, 4A, 14A y 14B, un planificador y unos ajustes con validación estricta en un formato de texto que edita NEXUSWAVE-STUDIO. Este codificador es propio del nodo, no el motor de AUDIO-DSP, aún no está en el chip y ningún receptor lo ha decodificado.",
        "Heute gibt es, nur mit Tests am PC erprobt: die drei Datenprofile, einen eigenen Codierer für die Gruppen 0A, 2A, 4A, 14A und 14B, einen Ablaufplaner und streng geprüfte Einstellungen in einem Textformat, das NEXUSWAVE-STUDIO bearbeitet. Dieser Codierer gehört zum Knoten, nicht zur Engine von AUDIO-DSP, läuft noch nicht auf dem Chip und kein Empfänger hat ihn decodiert.",
        "Aujourd'hui il y a, essayé uniquement avec des tests sur PC : les trois profils de données, un codeur propre des groupes 0A, 2A, 4A, 14A et 14B, un ordonnanceur et des réglages strictement vérifiés dans un format texte que NEXUSWAVE-STUDIO modifie. Ce codeur est propre au nœud, ce n'est pas le moteur d'AUDIO-DSP, il n'est pas encore sur la puce et aucun récepteur ne l'a décodé.",
        "Oggi ci sono, provati solo con test su PC: i tre profili di dati, un codificatore proprio dei gruppi 0A, 2A, 4A, 14A e 14B, uno schedulatore e impostazioni con validazione rigorosa in un formato di testo che NEXUSWAVE-STUDIO modifica. Questo codificatore è proprio del nodo, non il motore di AUDIO-DSP, non è ancora sul chip e nessun ricevitore lo ha decodificato.",
        "現在あるもの（PC上のテストでのみ確認）: 3つのデータプロファイル、グループ0A、2A、4A、14A、14Bの独自符号化器、スケジューラー、そしてNEXUSWAVE-STUDIOで編集できるテキスト形式の厳密に検証される設定。この符号化器はAUDIO-DSPのエンジンではなくノード独自のもので、まだチップには載っておらず、受信機で復号した例はありません。",
        "目前已有（仅在 PC 上测试过）：三种数据配置、节点自带的 0A、2A、4A、14A 和 14B 组编码器、调度器，以及经过严格校验、可由 NEXUSWAVE-STUDIO 编辑的文本格式设置。该编码器是节点自带的，并非 AUDIO-DSP 的引擎，尚未在芯片上运行，也尚未有接收机解码过。",
        "Hoje tem, experimentado apenas com testes no PC: os três perfis de dados, um codificador próprio dos grupos 0A, 2A, 4A, 14A e 14B, um escalonador e definições com validação estrita num formato de texto que o NEXUSWAVE-STUDIO edita. Este codificador é próprio do nó, não o motor do AUDIO-DSP, ainda não está no chip e nenhum recetor o descodificou.",
    ],
    "NODE-TRANSMITTER-CONTROL": [
        "Today it has, tried only with host tests: the interlock state machine and a simulated power sequence with inhibit, trips and timings read from a settings file. It drives no device and speaks to no transmitter.",
        "Hoy tiene, probado solo con pruebas en el PC: la máquina de estados de enclavamientos y una secuencia de potencia simulada con inhibición, disparos y tiempos leídos de un fichero de ajustes. No gobierna ningún dispositivo ni habla con ningún transmisor.",
        "Heute gibt es, nur mit Tests am PC erprobt: den Zustandsautomaten der Verriegelungen und eine simulierte Einschaltfolge mit Sperre, Abschaltungen und Zeiten aus einer Einstellungsdatei. Sie steuert kein Gerät und spricht mit keinem Sender.",
        "Aujourd'hui il y a, essayé uniquement avec des tests sur PC : la machine à états des verrouillages et une séquence de puissance simulée avec inhibition, déclenchements et temps lus dans un fichier de réglages. Elle ne commande aucun appareil et ne parle à aucun émetteur.",
        "Oggi ci sono, provati solo con test su PC: la macchina a stati degli interblocchi e una sequenza di potenza simulata con inibizione, scatti e tempi letti da un file di impostazioni. Non comanda alcun dispositivo e non dialoga con alcun trasmettitore.",
        "現在あるもの（PC上のテストでのみ確認）: インターロックの状態機械と、抑止、遮断、設定ファイルから読む時間を持つ模擬的な電源シーケンス。機器は一切駆動せず、送信機との通信もありません。",
        "目前已有（仅在 PC 上测试过）：联锁状态机，以及带禁止、跳闸和从设置文件读取时序的模拟上电序列。不驱动任何设备，也不与任何发射机通信。",
        "Hoje tem, experimentado apenas com testes no PC: a máquina de estados dos encravamentos e uma sequência de potência simulada com inibição, disparos e tempos lidos de um ficheiro de definições. Não comanda nenhum dispositivo nem comunica com nenhum emissor.",
    ],
    "TEST": [
        "Today it has a node simulator and a simulated chain with deterministic scenarios and injected faults (lost packets, jitter, clock drift, limiter). It is a simulation: there are no signal vectors and no bench yet.",
        "Hoy tiene un simulador de nodo y una cadena simulada con escenarios deterministas y fallos inyectados (paquetes perdidos, fluctuación, deriva de reloj, limitador). Es una simulación: todavía no hay vectores de señal ni banco.",
        "Heute gibt es einen Knotensimulator und eine simulierte Kette mit deterministischen Szenarien und eingespeisten Fehlern (Paketverlust, Jitter, Taktabweichung, Begrenzer). Es ist eine Simulation: Signalvektoren und Prüfstand gibt es noch nicht.",
        "Aujourd'hui il y a un simulateur de nœud et une chaîne simulée avec des scénarios déterministes et des pannes injectées (paquets perdus, gigue, dérive d'horloge, limiteur). C'est une simulation : il n'y a encore ni vecteurs de signal ni banc.",
        "Oggi ci sono un simulatore di nodo e una catena simulata con scenari deterministici e guasti iniettati (pacchetti persi, jitter, deriva del clock, limitatore). È una simulazione: non ci sono ancora vettori di segnale né banco.",
        "現在はノードシミュレーターと、障害を注入する決定的なシナリオを持つ模擬チェーン（パケット損失、ジッター、クロックのずれ、リミッター）があります。これはシミュレーションで、信号ベクトルもベンチもまだありません。",
        "目前已有节点模拟器，以及带确定性场景和注入故障（丢包、抖动、时钟漂移、限幅器）的模拟链。这只是仿真：尚无信号向量，也没有测试台。",
        "Hoje tem um simulador de nó e uma cadeia simulada com cenários determinísticos e falhas injetadas (pacotes perdidos, jitter, desvio do relógio, limitador). É uma simulação: ainda não há vetores de sinal nem bancada.",
    ],
    "UPDATER": [
        "It also holds a model of the check of a signed update package for a node and of the rollback of a bad one; nothing uses it yet and it reads no device or network.",
        "Tiene además un modelo de la comprobación de un paquete de actualización firmado para un nodo y de la vuelta atrás de uno defectuoso; todavía nada lo usa y no lee ningún dispositivo ni red.",
        "Außerdem enthält er ein Modell der Prüfung eines signierten Aktualisierungspakets für einen Knoten und des Zurücksetzens eines fehlerhaften; noch nutzt es nichts, und es liest weder Gerät noch Netz.",
        "Il contient aussi un modèle de la vérification d'un paquet de mise à jour signé pour un nœud et du retour arrière d'un paquet défectueux ; rien ne l'utilise encore et il ne lit ni appareil ni réseau.",
        "Contiene inoltre un modello della verifica di un pacchetto di aggiornamento firmato per un nodo e del ripristino di uno difettoso; ancora nulla lo usa e non legge alcun dispositivo né rete.",
        "ノード向けの署名付き更新パッケージの検証と、不良パッケージのロールバックのモデルもあります。まだどこからも使われておらず、機器やネットワークは読みません。",
        "还包含节点签名更新包校验与故障包回滚的模型；目前尚无任何代码使用它，也不读取任何设备或网络。",
        "Tem ainda um modelo da verificação de um pacote de atualização assinado para um nó e da reversão de um pacote defeituoso; ainda nada o usa e não lê qualquer dispositivo nem rede.",
    ],
}

PARTIAL_HONESTY = [
    "**Where it stands:** version 0.0.1. Beyond the skeleton there are the first pieces of the audio chain, tried only with automated tests and in simulation; the rest of the features below are planned. Nothing has been tried on real hardware.",
    "**Dónde está:** versión 0.0.1. Además del esqueleto hay las primeras piezas de la cadena de audio, probadas solo con pruebas automáticas y en simulación; el resto de las funciones de abajo están previstas. Nada se ha probado en hardware real.",
    "**Stand:** Version 0.0.1. Über das Grundgerüst hinaus gibt es die ersten Teile der Audiokette, nur mit automatischen Tests und in der Simulation erprobt; die übrigen unten beschriebenen Funktionen sind geplant. Nichts wurde auf echter Hardware erprobt.",
    "**Où en est le projet :** version 0.0.1. Au-delà de l'ébauche, il y a les premières pièces de la chaîne audio, essayées seulement avec des tests automatiques et en simulation ; les autres fonctions décrites ci-dessous sont prévues. Rien n'a été essayé sur du matériel réel.",
    "**A che punto è:** versione 0.0.1. Oltre allo scheletro ci sono i primi pezzi della catena audio, provati solo con test automatici e in simulazione; le altre funzioni descritte sotto sono previste. Nulla è stato provato su hardware reale.",
    "**現状:** バージョン0.0.1。骨組みに加えて、オーディオチェーンの最初の部分があり、自動テストとシミュレーションでのみ確認しています。以下のその他の機能は予定です。実機では何も試していません。",
    "**现状：** 0.0.1 版本。除骨架外，已有音频链的首批部分，仅通过自动化测试和仿真验证；下述其余功能均为计划内容。尚未在真实硬件上做任何试验。",
    "**Ponto da situação:** versão 0.0.1. Para além do esqueleto, existem as primeiras peças da cadeia de áudio, experimentadas apenas com testes automáticos e em simulação; as restantes funções descritas abaixo estão previstas. Nada foi experimentado em hardware real.",
]

_SOFTWARE = ["Partly written: the audio chain status is done and tried in simulation; the rest of the planned features are not written.",
             "Escrito en parte: el estado de la cadena de audio está hecho y probado en simulación; el resto de las funciones previstas no está escrito.",
             "Teilweise geschrieben: der Zustand der Audiokette ist fertig und in der Simulation erprobt; die übrigen geplanten Funktionen fehlen.",
             "Écrit en partie : l'état de la chaîne audio est fait et essayé en simulation ; les autres fonctions prévues ne sont pas écrites.",
             "Scritto in parte: lo stato della catena audio è fatto e provato in simulazione; le altre funzioni previste non sono scritte.",
             "一部実装済み。オーディオチェーンの状態はシミュレーションで確認済みで、その他の予定機能は未実装です。",
             "部分已编写：音频链状态已完成并在仿真中验证；其余计划功能尚未编写。",
             "Escrito em parte: o estado da cadeia de áudio está feito e experimentado em simulação; as restantes funções previstas não estão escritas."]
_TESTS = ["Automated tests with synthetic data and stand-ins; no real equipment, no real broker and no browser.",
          "Pruebas automáticas con datos sintéticos y dobles; sin equipos reales, sin broker real y sin navegador.",
          "Automatische Tests mit synthetischen Daten und Ersatzobjekten; keine echten Geräte, kein echter Broker und kein Browser.",
          "Tests automatiques avec des données synthétiques et des doublures ; ni matériel réel, ni vrai broker, ni navigateur.",
          "Test automatici con dati sintetici e sostituti; nessun apparecchio reale, nessun broker reale e nessun browser.",
          "合成データと代替オブジェクトによる自動テスト。実機、実際のブローカー、ブラウザーでは未確認です。",
          "使用合成数据和替身的自动化测试；未使用真实设备、真实代理或浏览器。",
          "Testes automáticos com dados sintéticos e dobles; sem equipamento real, sem broker real e sem navegador."]


def partial_status_rows(status_rows):
    """The default rows with the software and tests lines replaced."""
    return [("🟠", status_rows[0][1], _SOFTWARE), ("🟠", status_rows[1][1], _TESTS), status_rows[2], status_rows[3]]


# The same for the repositories whose first pieces are not the audio chain.
PIECES_HONESTY = [
    "**Where it stands:** version 0.0.1. Beyond the skeleton there are first working pieces, tried only with automated tests on a PC; the rest of the features below are planned. Nothing has been tried on real hardware.",
    "**Dónde está:** versión 0.0.1. Además del esqueleto hay unas primeras piezas que funcionan, probadas solo con pruebas automáticas en un PC; el resto de las funciones de abajo están previstas. Nada se ha probado en hardware real.",
    "**Stand:** Version 0.0.1. Über das Grundgerüst hinaus gibt es erste funktionierende Teile, nur mit automatischen Tests am PC erprobt; die übrigen unten beschriebenen Funktionen sind geplant. Nichts wurde auf echter Hardware erprobt.",
    "**Où en est le projet :** version 0.0.1. Au-delà de l'ébauche, il y a de premières pièces qui fonctionnent, essayées seulement avec des tests automatiques sur PC ; les autres fonctions décrites ci-dessous sont prévues. Rien n'a été essayé sur du matériel réel.",
    "**A che punto è:** versione 0.0.1. Oltre allo scheletro ci sono i primi pezzi funzionanti, provati solo con test automatici su PC; le altre funzioni descritte sotto sono previste. Nulla è stato provato su hardware reale.",
    "**現状:** バージョン0.0.1。骨組みに加えて、動作する最初の部品があり、PC上の自動テストでのみ確認しています。以下のその他の機能は予定です。実機では何も試していません。",
    "**现状：** 0.0.1 版本。除骨架外，已有首批可运行的部分，仅在 PC 上通过自动化测试验证；下述其余功能均为计划内容。尚未在真实硬件上做任何试验。",
    "**Ponto da situação:** versão 0.0.1. Para além do esqueleto, há umas primeiras peças que funcionam, experimentadas apenas com testes automáticos num PC; as restantes funções descritas abaixo estão previstas. Nada foi experimentado em hardware real.",
]

_PIECES_SOFTWARE = [
    "Partly written: the first pieces exist; the rest of the planned features are not written.",
    "Escrito en parte: existen las primeras piezas; el resto de las funciones previstas no está escrito.",
    "Teilweise geschrieben: die ersten Teile sind da; die übrigen geplanten Funktionen fehlen.",
    "Écrit en partie : les premières pièces existent ; les autres fonctions prévues ne sont pas écrites.",
    "Scritto in parte: esistono i primi pezzi; le altre funzioni previste non sono scritte.",
    "一部実装済み。最初の部品はありますが、その他の予定機能は未実装です。",
    "部分已编写：首批部分已有，其余计划功能尚未编写。",
    "Escrito em parte: existem as primeiras peças; as restantes funções previstas não estão escritas.",
]
_PIECES_TESTS = [
    "Automated tests on a PC with made-up data; no real equipment.",
    "Pruebas automáticas en un PC con datos inventados; sin equipos reales.",
    "Automatische Tests am PC mit erfundenen Daten; keine echten Geräte.",
    "Tests automatiques sur PC avec des données inventées ; aucun matériel réel.",
    "Test automatici su PC con dati inventati; nessun apparecchio reale.",
    "PC上で作成したデータによる自動テスト。実機は使っていません。",
    "在 PC 上使用构造数据的自动化测试；未使用真实设备。",
    "Testes automáticos num PC com dados inventados; sem equipamento real.",
]


def pieces_status_rows(status_rows):
    """The default rows with the software and tests lines of a repository with first pieces."""
    return [("🟠", status_rows[0][1], _PIECES_SOFTWARE), ("🟠", status_rows[1][1], _PIECES_TESTS), status_rows[2], status_rows[3]]

# Later additions to the sentences above, one entry per language.
_MORE = {
    "SERVER": [
        ' With a data folder it keeps the node list across restarts and can have accounts (administrator, technician, operator and observer), sessions, a second factor that is off by default, an audit log and encrypted backup and restore; a read token and a login for reading are optional and off by default in the server; the installer turns the login for reading on. It can update itself and Studio from GitHub releases or from a signed package: both ways are off by default and only for the administrator. None of this has been run on a real machine; see docs/ACCOUNTS.md, docs/UPDATES.md and CHANGELOG.md.',
        ' Con una carpeta de datos conserva la lista de nodos entre reinicios y puede tener cuentas (administrador, técnico, operador y observador), sesiones, un segundo factor apagado por defecto, un registro de auditoría y copia y restauración cifradas; el token de lectura y el inicio de sesión para leer son opcionales y están apagados por defecto en el servidor; el instalador enciende el inicio de sesión para leer. Puede actualizarse a sí mismo y a Studio desde las releases de GitHub o desde un paquete firmado: las dos vías están apagadas por defecto y son solo para el administrador. Nada de esto se ha ejecutado en una máquina real; ver docs/ACCOUNTS.md, docs/UPDATES.md y CHANGELOG.md.',
        ' Mit einem Datenordner behält er die Knotenliste über Neustarts und kann Konten (Administrator, Techniker, Bediener und Beobachter), Sitzungen, einen standardmäßig ausgeschalteten zweiten Faktor, ein Protokoll sowie verschlüsselte Sicherung und Wiederherstellung haben; Lese-Token und Anmeldung zum Lesen sind optional und im Server standardmäßig aus; das Installationsprogramm schaltet die Anmeldung zum Lesen ein. Er kann sich selbst und Studio aus GitHub-Releases oder aus einem signierten Paket aktualisieren: beide Wege sind standardmäßig aus und nur für den Administrator. Nichts davon lief auf einer echten Maschine; siehe docs/ACCOUNTS.md, docs/UPDATES.md und CHANGELOG.md.',
        " Avec un dossier de données, il conserve la liste des nœuds d'un redémarrage à l'autre et peut avoir des comptes (administrateur, technicien, opérateur et observateur), des sessions, un second facteur désactivé par défaut, un journal d'audit ainsi que la sauvegarde et la restauration chiffrées ; le jeton de lecture et la connexion pour lire sont facultatifs et désactivés par défaut dans le serveur ; l'installateur active la connexion pour lire. Il peut se mettre à jour, ainsi que Studio, depuis les releases GitHub ou depuis un paquet signé : les deux voies sont désactivées par défaut et réservées à l'administrateur. Rien de cela n'a été exécuté sur une machine réelle ; voir docs/ACCOUNTS.md, docs/UPDATES.md et CHANGELOG.md.",
        " Con una cartella dati conserva l'elenco dei nodi tra i riavvii e può avere account (amministratore, tecnico, operatore e osservatore), sessioni, un secondo fattore disattivato per impostazione predefinita, un registro di audit e backup e ripristino cifrati; il token di lettura e l'accesso per leggere sono facoltativi e disattivati per impostazione predefinita nel server; il programma di installazione attiva l'accesso per leggere. Può aggiornare se stesso e Studio dalle release di GitHub o da un pacchetto firmato: entrambe le vie sono disattivate per impostazione predefinita e riservate all'amministratore. Nulla di ciò è stato eseguito su una macchina reale; vedi docs/ACCOUNTS.md, docs/UPDATES.md e CHANGELOG.md.",
        'データフォルダーを指定すると、ノード一覧は再起動後も保持され、アカウント（管理者、技術者、操作者、閲覧者）、セッション、既定で無効の二要素認証、監査ログ、暗号化されたバックアップと復元を利用できます。読み取りトークンと閲覧時のログインは任意で、サーバー自体では既定で無効です。インストーラーは閲覧時のログインを有効にします。GitHubのリリースまたは署名付きパッケージから自身とStudioを更新できますが、どちらの方法も既定で無効で、管理者専用です。これらは実機では実行していません。docs/ACCOUNTS.md、docs/UPDATES.md、CHANGELOG.md を参照してください。',
        '指定数据目录后，节点列表在重启后保留，并可使用账户（管理员、技术员、操作员和观察员）、会话、默认关闭的双重验证、审计日志以及加密的备份与恢复；读取令牌和读取时登录为可选功能，服务器本身默认关闭；安装程序会开启读取时登录。它可以从 GitHub 发布版本或签名软件包更新自身和 Studio：两种方式均默认关闭，且仅限管理员。以上功能尚未在真实机器上运行；参见 docs/ACCOUNTS.md、docs/UPDATES.md 和 CHANGELOG.md。',
        ' Com uma pasta de dados conserva a lista de nós entre reinícios e pode ter contas (administrador, técnico, operador e observador), sessões, um segundo fator desligado por predefinição, um registo de auditoria e cópia e reposição cifradas; o token de leitura e o início de sessão para ler são opcionais e estão desligados por predefinição no servidor; o instalador liga o início de sessão para ler. Pode atualizar-se a si próprio e ao Studio a partir das releases do GitHub ou de um pacote assinado: as duas vias estão desligadas por predefinição e são só para o administrador. Nada disto foi executado numa máquina real; ver docs/ACCOUNTS.md, docs/UPDATES.md e CHANGELOG.md.',
    ],
    "STUDIO": [
        ' It has an accounts panel (sign in with an optional second factor and, by role, manage accounts, read the audit log and save or restore an encrypted backup) and an updates panel for the administrator, which needs updates switched on in the server, where they are off by default. Colour themes are chosen in the header. The accounts and updates panels have not been tried in a browser against the server, and of the themes only the brand one has been seen. An RDS editor checks the settings of a station and saves them to a file; it sends nothing and has not been tried in a browser.',
        ' Tiene un panel de cuentas (inicio de sesión con segundo factor opcional y, según el rol, gestionar cuentas, leer el registro de auditoría y guardar o restaurar una copia cifrada) y un panel de actualizaciones para el administrador, que necesita las actualizaciones encendidas en el servidor, donde están apagadas por defecto. Los temas de color se eligen en la cabecera. Los paneles de cuentas y actualizaciones no se han probado en un navegador contra el servidor, y de los temas solo se ha visto el de la marca. Un editor de RDS comprueba los ajustes de una emisora y los guarda en un fichero; no envía nada y no se ha probado en un navegador.',
        ' Es gibt ein Kontenfeld (Anmeldung mit optionalem zweitem Faktor und je nach Rolle Konten verwalten, das Protokoll lesen und eine verschlüsselte Sicherung speichern oder zurückspielen) und ein Aktualisierungsfeld für den Administrator; dafür müssen die Aktualisierungen im Server eingeschaltet sein, wo sie standardmäßig aus sind. Farbthemen werden in der Kopfzeile gewählt. Konten- und Aktualisierungsfeld wurden nicht im Browser gegen den Server erprobt, und von den Themen wurde nur das Markenthema gesehen. Ein RDS-Editor prüft die Einstellungen eines Senders und speichert sie in einer Datei; er sendet nichts und wurde nicht im Browser erprobt.',
        " Elle a un panneau des comptes (connexion avec second facteur facultatif et, selon le rôle, gestion des comptes, lecture du journal d'audit, sauvegarde ou restauration chiffrée) et un panneau des mises à jour pour l'administrateur, qui exige que les mises à jour soient activées sur le serveur, où elles sont désactivées par défaut. Les thèmes de couleur se choisissent dans l'en-tête. Les panneaux des comptes et des mises à jour n'ont pas été essayés dans un navigateur face au serveur, et seul le thème de la marque a été vu. Un éditeur RDS vérifie les réglages d'une station et les enregistre dans un fichier ; il n'envoie rien et n'a pas été essayé dans un navigateur.",
        " Ha un pannello degli account (accesso con secondo fattore facoltativo e, secondo il ruolo, gestione degli account, lettura del registro di audit, salvataggio o ripristino di un backup cifrato) e un pannello degli aggiornamenti per l'amministratore, che richiede gli aggiornamenti attivati nel server, dove sono disattivati per impostazione predefinita. I temi colore si scelgono nell'intestazione. I pannelli di account e aggiornamenti non sono stati provati in un browser con il server, e dei temi è stato visto solo quello del marchio. Un editor RDS controlla le impostazioni di un'emittente e le salva in un file; non invia nulla e non è stato provato in un browser.",
        'アカウントパネル（任意の二要素認証付きサインイン。権限に応じてアカウント管理、監査ログの閲覧、暗号化バックアップの保存と復元）と、管理者向けの更新パネルがあります。更新パネルを使うには、サーバー側で更新を有効にする必要があります（既定では無効）。配色テーマはヘッダーで選びます。アカウントと更新のパネルはサーバーに接続したブラウザーでは試しておらず、テーマはブランドテーマのみ表示を確認しています。RDSエディターは放送局の設定を確認してファイルに保存します。何も送信せず、ブラウザーでは試していません。',
        '提供账户面板（登录可选双重验证；按角色管理账户、查看审计日志、保存或恢复加密备份）和面向管理员的更新面板，使用更新面板需先在服务器上开启更新（默认关闭）。配色主题在页眉中选择。账户和更新面板尚未在浏览器中与服务器联调，主题中仅查看过品牌主题。RDS 编辑器检查电台设置并保存到文件；它不发送任何内容，尚未在浏览器中试用。',
        ' Tem um painel de contas (início de sessão com segundo fator opcional e, conforme a função, gerir contas, ler o registo de auditoria e guardar ou repor uma cópia cifrada) e um painel de atualizações para o administrador, que precisa das atualizações ligadas no servidor, onde estão desligadas por predefinição. Os temas de cor escolhem-se no cabeçalho. Os painéis de contas e de atualizações não foram experimentados num navegador com o servidor e, dos temas, só se viu o da marca. Um editor de RDS verifica as definições de uma estação e guarda-as num ficheiro; não envia nada e não foi experimentado num navegador.',
    ],
    "API": [
        ' The server contract also declares the optional read token and the routes for accounts and sessions, the audit log, backup and restore, and administrator updates.',
        ' El contrato del servidor declara además el token de lectura opcional y las rutas de cuentas y sesiones, registro de auditoría, copia y restauración, y actualizaciones del administrador.',
        ' Der Serververtrag beschreibt außerdem das optionale Lese-Token und die Routen für Konten und Sitzungen, das Protokoll, Sicherung und Wiederherstellung sowie Aktualisierungen durch den Administrator.',
        " Le contrat du serveur déclare aussi le jeton de lecture facultatif et les routes des comptes et sessions, du journal d'audit, de la sauvegarde et restauration et des mises à jour par l'administrateur.",
        " Il contratto del server dichiara anche il token di lettura facoltativo e le rotte per account e sessioni, registro di audit, backup e ripristino e aggiornamenti dell'amministratore.",
        'サーバー契約では、任意の読み取りトークンと、アカウントとセッション、監査ログ、バックアップと復元、管理者による更新の各ルートも定義しています。',
        '服务器契约还声明了可选的读取令牌，以及账户与会话、审计日志、备份与恢复和管理员更新等路由。',
        ' O contrato do servidor declara também o token de leitura opcional e as rotas de contas e sessões, registo de auditoria, cópia e reposição e atualizações do administrador.',
    ],
}
EXTRA_TODAY.update({key: [old + new for old, new in zip(EXTRA_TODAY[key], more)] for key, more in _MORE.items()})
EXTRA_TODAY["ANDROID"] = [
    'The first screen also has a selector of colour themes, the same catalogue as NEXUSWAVE-STUDIO, with the brand theme first; the choice is remembered on the phone. It has not been seen on a device.',
    'La primera pantalla tiene además un selector de temas de color, el mismo catálogo que NEXUSWAVE-STUDIO, con el tema de la marca primero; la elección se recuerda en el móvil. No se ha visto en un dispositivo.',
    'Der erste Bildschirm hat außerdem eine Auswahl von Farbthemen, denselben Katalog wie NEXUSWAVE-STUDIO, mit dem Markenthema zuerst; die Wahl bleibt auf dem Telefon gespeichert. Auf einem Gerät wurde es nicht gesehen.',
    "Le premier écran a aussi un sélecteur de thèmes de couleur, le même catalogue que NEXUSWAVE-STUDIO, avec le thème de la marque en premier ; le choix est mémorisé sur le téléphone. Il n'a pas été vu sur un appareil.",
    'La prima schermata ha anche un selettore di temi colore, lo stesso catalogo di NEXUSWAVE-STUDIO, con il tema del marchio per primo; la scelta viene ricordata sul telefono. Non è stato visto su un dispositivo.',
    '最初の画面には配色テーマの選択もあります。NEXUSWAVE-STUDIOと同じ一覧で、ブランドテーマが先頭です。選択は端末に保存されます。実機では確認していません。',
    '首个界面还提供配色主题选择，与 NEXUSWAVE-STUDIO 的目录相同，品牌主题排在首位；选择会保存在手机上。尚未在设备上查看过。',
    'O primeiro ecrã tem ainda um seletor de temas de cor, o mesmo catálogo do NEXUSWAVE-STUDIO, com o tema da marca em primeiro; a escolha é recordada no telemóvel. Não foi visto num dispositivo.',
]

# The state of the server and of Studio, which have more than the other partial repositories.
SERVICE_HONESTY = [
    '**Where it stands:** version 0.0.1. Beyond the skeleton there are the first pieces of the audio chain, optional accounts and updates that are off by default, tried only with automated tests and in simulation; the rest of the features below are planned. Nothing has been tried on real hardware.',
    '**Dónde está:** versión 0.0.1. Más allá del esqueleto hay las primeras piezas de la cadena de audio, cuentas opcionales y actualizaciones apagadas por defecto, probadas solo con pruebas automáticas y en simulación; el resto de las funciones de abajo está previsto. Nada se ha probado en hardware real.',
    '**Stand:** Version 0.0.1. Über das Grundgerüst hinaus gibt es die ersten Teile der Audiokette, optionale Konten und standardmäßig ausgeschaltete Aktualisierungen, nur mit automatischen Tests und in der Simulation erprobt; die übrigen unten genannten Funktionen sind geplant. Auf echter Hardware wurde nichts erprobt.',
    "**Où en est le projet :** version 0.0.1. Au-delà du squelette, il y a les premiers éléments de la chaîne audio, des comptes facultatifs et des mises à jour désactivées par défaut, essayés seulement avec des tests automatiques et en simulation ; les autres fonctions ci-dessous sont prévues. Rien n'a été essayé sur du matériel réel.",
    '**A che punto è:** versione 0.0.1. Oltre allo scheletro ci sono i primi pezzi della catena audio, account facoltativi e aggiornamenti disattivati per impostazione predefinita, provati solo con test automatici e in simulazione; le altre funzioni qui sotto sono previste. Nulla è stato provato su hardware reale.',
    '**現状:** バージョン 0.0.1。骨組みに加えて、オーディオチェーンの最初の部分、任意のアカウント、既定で無効の更新機能があります。自動テストとシミュレーションでのみ確認しています。以下のその他の機能は計画段階です。実機では何も試していません。',
    '**现状：** 版本 0.0.1。在骨架之外，已有音频链的首批部分、可选账户和默认关闭的更新功能，仅经过自动化测试和仿真验证；下列其余功能为计划内容。尚未在真实硬件上进行任何测试。',
    '**Ponto da situação:** versão 0.0.1. Além do esqueleto há as primeiras peças da cadeia de áudio, contas opcionais e atualizações desligadas por predefinição, experimentadas apenas com testes automáticos e em simulação; as restantes funções abaixo estão previstas. Nada foi experimentado em hardware real.',
]
_SERVICE_SOFTWARE = [
    'Partly written: the audio chain status, the read token, accounts and updates are written and tried only with tests and in simulation; other planned features are not written.',
    'Escrito en parte: el estado de la cadena de audio, el token de lectura, las cuentas y las actualizaciones están escritos y probados solo con pruebas y en simulación; otras funciones previstas no están escritas.',
    'Teilweise geschrieben: Zustand der Audiokette, Lese-Token, Konten und Aktualisierungen sind geschrieben und nur mit Tests und in der Simulation erprobt; andere geplante Funktionen fehlen.',
    "Écrit en partie : l'état de la chaîne audio, le jeton de lecture, les comptes et les mises à jour sont écrits et essayés seulement avec des tests et en simulation ; d'autres fonctions prévues ne sont pas écrites.",
    'Scritto in parte: lo stato della catena audio, il token di lettura, gli account e gli aggiornamenti sono scritti e provati solo con test e in simulazione; altre funzioni previste non sono scritte.',
    '一部実装済み。オーディオチェーンの状態、読み取りトークン、アカウント、更新は実装済みで、テストとシミュレーションでのみ確認しています。その他の予定機能は未実装です。',
    '部分已编写：音频链状态、读取令牌、账户和更新功能已编写，仅经过测试和仿真验证；其他计划功能尚未编写。',
    'Escrito em parte: o estado da cadeia de áudio, o token de leitura, as contas e as atualizações estão escritos e experimentados apenas com testes e em simulação; outras funções previstas não estão escritas.',
]


def service_status_rows(rows):
    """The partial state rows with the software row of the server and Studio."""
    partial = partial_status_rows(rows)
    light, areas, _ = partial[0]
    return [(light, areas, _SERVICE_SOFTWARE), *partial[1:]]
