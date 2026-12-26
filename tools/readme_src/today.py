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
        "Both clients read GET /api/v1/chain strictly, raise typed errors that carry the server code and build valid message envelopes; tried against stand-in servers and, on a development machine, against the current NEXUSWAVE-SERVER with simulated data. Both can send the read token of a server that asks for one and can listen to its event socket (in TypeScript, the token on that socket needs Node.js).",
        "Ambos clientes leen GET /api/v1/chain de forma estricta, lanzan errores tipados con el código del servidor y construyen envolventes de mensaje válidas; probado contra servidores de pruebas y, en un equipo de desarrollo, contra el NEXUSWAVE-SERVER actual con datos simulados. Ambos pueden enviar el token de lectura a un servidor que lo pida y escuchar su socket de eventos (en TypeScript, el token en ese socket requiere Node.js).",
        "Beide Clients lesen GET /api/v1/chain streng, lösen typisierte Fehler mit dem Servercode aus und erzeugen gültige Nachrichtenumschläge; gegen Ersatzserver und auf einem Entwicklungsrechner gegen den aktuellen NEXUSWAVE-SERVER mit simulierten Daten erprobt. Beide können das Lese-Token an einen Server senden, der eines verlangt, und seinen Ereignis-Socket mitlesen (in TypeScript braucht das Token auf diesem Socket Node.js).",
        "Les deux clients lisent GET /api/v1/chain de façon stricte, lèvent des erreurs typées portant le code du serveur et construisent des enveloppes de message valides ; essayé contre des serveurs de substitution et, sur une machine de développement, contre le NEXUSWAVE-SERVER actuel avec des données simulées. Les deux peuvent envoyer le jeton de lecture à un serveur qui le demande et écouter son socket d'événements (en TypeScript, le jeton sur ce socket nécessite Node.js).",
        "Entrambi i client leggono GET /api/v1/chain in modo rigoroso, sollevano errori tipizzati con il codice del server e costruiscono buste di messaggio valide; provato contro server sostitutivi e, su un computer di sviluppo, contro il NEXUSWAVE-SERVER attuale con dati simulati. Entrambi possono inviare il token di lettura a un server che lo richiede e ascoltare il suo socket degli eventi (in TypeScript, il token su quel socket richiede Node.js).",
        "どちらのクライアントも GET /api/v1/chain を厳密に読み取り、サーバーのコードを含む型付きエラーを発生させ、有効なメッセージエンベロープを作成します。確認は模擬サーバーと、開発用コンピューターでの現行の NEXUSWAVE-SERVER（シミュレーションデータ）を使った試験です。どちらも、要求するサーバーには読み取りトークンを送り、イベントソケットを受信できます（TypeScript では、このソケットでのトークン送信に Node.js が必要です）。",
        "两个客户端都会严格读取 GET /api/v1/chain，抛出带服务器错误码的类型化错误，并构造有效的消息信封；已针对替身服务器测试，并在开发计算机上使用模拟数据针对当前的 NEXUSWAVE-SERVER 测试。两个客户端都能向要求读取令牌的服务器发送令牌，并监听其事件套接字（在 TypeScript 中，该套接字上的令牌需要 Node.js）。",
        "Ambos os clientes leem GET /api/v1/chain de forma estrita, geram erros tipados com o código do servidor e constroem envelopes de mensagem válidos; experimentado contra servidores de substituição e, numa máquina de desenvolvimento, contra o NEXUSWAVE-SERVER atual com dados simulados. Ambos podem enviar o token de leitura a um servidor que o peça e ouvir o seu socket de eventos (em TypeScript, o token nesse socket precisa de Node.js).",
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
        "Today its portable core puts a silence detector and a selector between a primary and a backup source in front of the broadcast audio processor of AUDIO-DSP (a locked copy), with stored profiles and a few commands; tried only with host tests and made-up signals. The image for the ESP32-P4-ETH board has the network, the settings on the serial port and signed updates, off by default; it does not process or read any audio and has not run on the board.",
        "Hoy su núcleo portable pone un detector de silencio y un selector entre fuente principal y de reserva delante del procesador de audio para radiodifusión de AUDIO-DSP (una copia bloqueada), con perfiles guardados y unos pocos comandos; probado solo con pruebas en el PC y señales inventadas. La imagen para la placa ESP32-P4-ETH tiene la red, los ajustes por el puerto serie y las actualizaciones firmadas, apagadas por defecto; no procesa ni lee audio y no se ha ejecutado en la placa.",
        "Heute setzt sein portabler Kern einen Stilledetektor und eine Umschaltung zwischen Haupt- und Reservequelle vor den Rundfunk-Audioprozessor aus AUDIO-DSP (eine gesperrte Kopie), mit gespeicherten Profilen und wenigen Befehlen; nur mit Tests am PC und erfundenen Signalen erprobt. Das Image für die Platine ESP32-P4-ETH enthält Netzwerk, Einstellungen über die serielle Schnittstelle und signierte Updates (ab Werk aus); es liest und verarbeitet kein Audio und lief nicht auf der Platine.",
        "Aujourd'hui son cœur portable place un détecteur de silence et un sélecteur entre source principale et de secours devant le processeur audio de radiodiffusion d'AUDIO-DSP (une copie verrouillée), avec des profils enregistrés et quelques commandes ; essayé uniquement avec des tests sur PC et des signaux inventés. L'image pour la carte ESP32-P4-ETH contient le réseau, les réglages par le port série et les mises à jour signées, désactivées par défaut ; elle ne lit ni ne traite aucun audio et n'a pas tourné sur la carte.",
        "Oggi il suo nucleo portabile mette un rilevatore di silenzio e un selettore tra sorgente principale e di riserva davanti al processore audio per radiodiffusione di AUDIO-DSP (una copia bloccata), con profili salvati e pochi comandi; provato solo con test su PC e segnali inventati. L'immagine per la scheda ESP32-P4-ETH ha la rete, le impostazioni dalla porta seriale e gli aggiornamenti firmati, spenti in origine; non legge né elabora audio e non è stata eseguita sulla scheda.",
        "現在、移植可能なコアは、無音検出器と主系・予備系の切替器の後にAUDIO-DSPの放送用オーディオプロセッサー（ロック付きコピー）を置き、保存できるプロファイルといくつかの命令を備えています。PC上のテストと模擬信号でのみ確認しています。ESP32-P4-ETHボード向けのイメージにはネットワーク、シリアルポートからの設定、署名付き更新（初期状態はオフ）があります。音声の読み取りや処理は行わず、ボード上では動かしていません。",
        "目前其可移植内核在主用与备用音源的静音检测和切换之后接入 AUDIO-DSP 的广播音频处理器（锁定副本），支持保存配置和少量命令；仅通过 PC 测试和虚构信号验证。面向 ESP32-P4-ETH 主板的镜像包含网络、串口设置和签名更新（默认关闭）；它不读取也不处理任何音频，且尚未在主板上运行。",
        "Hoje o seu núcleo portável põe um detetor de silêncio e um seletor entre fonte principal e de reserva antes do processador de áudio para radiodifusão do AUDIO-DSP (uma cópia bloqueada), com perfis guardados e alguns comandos; experimentado apenas com testes no PC e sinais inventados. A imagem para a placa ESP32-P4-ETH tem a rede, as definições pela porta série e as atualizações assinadas, desligadas por omissão; não lê nem processa áudio e não foi executada na placa.",
    ],
    "NODE-MONITOR": [
        "Today it has, tried only with host tests: alarm limits for level, pilot, RDS and frequency deviation and silence detection read from settings files, statistics of a period, the audio.mpx.status telemetry message and a simulated node that prints it. An analyser of MPX samples (deviation, pilot, RDS and audio levels), an RDS decoder and the PC program mpx_monitor have been tried only on simulated signals. The firmware analyses no input, and no received signal has been measured.",
        "Hoy tiene, probado solo con pruebas en el PC: límites de alarma de nivel, piloto, RDS y desviación de frecuencia y detección de silencio leídos de ficheros de ajustes, estadísticas de un periodo, el mensaje de telemetría audio.mpx.status y un nodo simulado que lo imprime. Un analizador de muestras MPX (desviación, niveles de piloto, RDS y audio), un decodificador RDS y el programa de PC mpx_monitor se han probado solo con señales simuladas. El firmware no analiza ninguna entrada y no se ha medido ninguna señal recibida.",
        "Heute gibt es, nur mit Tests am PC erprobt: Alarmgrenzen für Pegel, Pilotton, RDS und Frequenzhub sowie Stilleerkennung aus Einstellungsdateien, Statistik über einen Zeitraum, die Telemetrienachricht audio.mpx.status und einen simulierten Knoten, der sie ausgibt. Ein Analysator für MPX-Abtastwerte (Frequenzhub, Pilot-, RDS- und Audiopegel), ein RDS-Decoder und das PC-Programm mpx_monitor wurden nur mit simulierten Signalen erprobt. Die Firmware analysiert keinen Eingang, und es wurde kein empfangenes Signal gemessen.",
        "Aujourd'hui il y a, essayé uniquement avec des tests sur PC : des limites d'alarme de niveau, de pilote, de RDS et d'excursion de fréquence et la détection de silence lues dans des fichiers de réglages, des statistiques sur une période, le message de télémétrie audio.mpx.status et un nœud simulé qui l'affiche. Un analyseur d'échantillons MPX (excursion, niveaux du pilote, du RDS et de l'audio), un décodeur RDS et le programme PC mpx_monitor n'ont été essayés qu'avec des signaux simulés. Le micrologiciel n'analyse aucune entrée et aucun signal reçu n'a été mesuré.",
        "Oggi ci sono, provati solo con test su PC: limiti di allarme per livello, pilota, RDS e deviazione di frequenza e rilevamento del silenzio letti da file di impostazioni, statistiche di un periodo, il messaggio di telemetria audio.mpx.status e un nodo simulato che lo stampa. Un analizzatore di campioni MPX (deviazione, livelli di pilota, RDS e audio), un decodificatore RDS e il programma per PC mpx_monitor sono stati provati solo con segnali simulati. Il firmware non analizza alcun ingresso e nessun segnale ricevuto è stato misurato.",
        "現在あるもの（PC上のテストでのみ確認）: 設定ファイルから読み込むレベル、パイロット、RDS、周波数偏移の警報限界と無音検出、期間の統計、テレメトリメッセージ audio.mpx.status、それを出力する模擬ノード。MPXサンプルの解析器（周波数偏移、パイロット、RDS、音声のレベル）、RDSデコーダー、PCプログラム mpx_monitor は模擬信号でのみ確認しています。ファームウェアは入力を解析せず、受信した信号を測定したことはありません。",
        "目前已有（仅在 PC 上测试过）：从设置文件读取的电平、导频、RDS 和频偏告警限值与静音检测、一段时间的统计、遥测消息 audio.mpx.status，以及打印该消息的模拟节点。MPX 采样分析器（频偏、导频、RDS 和音频电平）、RDS 解码器和 PC 程序 mpx_monitor 仅用模拟信号测试过。固件不分析任何输入，从未测量过任何接收信号。",
        "Hoje tem, experimentado apenas com testes no PC: limites de alarme de nível, piloto, RDS e desvio de frequência e deteção de silêncio lidos de ficheiros de definições, estatísticas de um período, a mensagem de telemetria audio.mpx.status e um nó simulado que a mostra. Um analisador de amostras MPX (desvio, níveis de piloto, RDS e áudio), um descodificador RDS e o programa de PC mpx_monitor foram experimentados apenas com sinais simulados. O firmware não analisa nenhuma entrada e nunca se mediu um sinal recebido.",
    ],
    "NODE-RDS": [
        "Today it has, tried only with host tests: the three data profiles, the RDS engine of AUDIO-DSP as a locked copy (groups 0A, 2A, 4A, 14A and 14B, a scheduler, and settings with strict validation in a text form that NEXUSWAVE-STUDIO edits). The same engine feeds the modulator of AUDIO-DSP, tried there in simulation; this node does not generate the subcarrier yet and no radio receiver has decoded it. The settings can also arrive from the server as the order rds.apply, tried on a simulated node; the firmware that receives it over MQTT has never run on a board.",
        "Hoy tiene, probado solo con pruebas en el PC: los tres perfiles de datos y el motor RDS de AUDIO-DSP como copia bloqueada (grupos 0A, 2A, 4A, 14A y 14B, un planificador y unos ajustes con validación estricta en un formato de texto que edita NEXUSWAVE-STUDIO). El mismo motor alimenta el modulador de AUDIO-DSP, probado allí en simulación; este nodo aún no genera la subportadora y ningún receptor de radio la ha decodificado. Los ajustes también pueden llegar del servidor como la orden rds.apply, probada en un nodo simulado; el firmware que la recibe por MQTT nunca ha funcionado en una placa.",
        "Heute gibt es, nur mit Tests am PC erprobt: die drei Datenprofile und die RDS-Engine von AUDIO-DSP als gesperrte Kopie (Gruppen 0A, 2A, 4A, 14A und 14B, einen Ablaufplaner und streng geprüfte Einstellungen in einem Textformat, das NEXUSWAVE-STUDIO bearbeitet). Dieselbe Engine speist den Modulator von AUDIO-DSP, dort in der Simulation erprobt; dieser Knoten erzeugt den Unterträger noch nicht, und kein Radioempfänger hat ihn decodiert. Die Einstellungen können auch als Befehl rds.apply vom Server kommen, erprobt an einem simulierten Knoten; die Firmware, die ihn über MQTT empfängt, lief noch auf keiner Platine.",
        "Aujourd'hui il y a, essayé uniquement avec des tests sur PC : les trois profils de données et le moteur RDS d'AUDIO-DSP sous forme de copie verrouillée (groupes 0A, 2A, 4A, 14A et 14B, un ordonnanceur et des réglages strictement vérifiés dans un format texte que NEXUSWAVE-STUDIO modifie). Le même moteur alimente le modulateur d'AUDIO-DSP, essayé là en simulation ; ce nœud ne génère pas encore la sous-porteuse et aucun récepteur radio ne l'a décodée. Les réglages peuvent aussi venir du serveur sous forme de l'ordre rds.apply, essayé sur un nœud simulé ; le firmware qui le reçoit par MQTT n'a jamais tourné sur une carte.",
        "Oggi ci sono, provati solo con test su PC: i tre profili di dati e il motore RDS di AUDIO-DSP come copia bloccata (gruppi 0A, 2A, 4A, 14A e 14B, uno schedulatore e impostazioni con validazione rigorosa in un formato di testo che NEXUSWAVE-STUDIO modifica). Lo stesso motore alimenta il modulatore di AUDIO-DSP, provato lì in simulazione; questo nodo non genera ancora la sottoportante e nessun ricevitore radio l'ha decodificata. Le impostazioni possono arrivare anche dal server con il comando rds.apply, provato su un nodo simulato; il firmware che lo riceve via MQTT non è mai stato eseguito su una scheda.",
        "現在あるもの（PC上のテストでのみ確認）: 3つのデータプロファイルと、ロック付きコピーとして持つAUDIO-DSPのRDSエンジン（グループ0A、2A、4A、14A、14B、スケジューラー、NEXUSWAVE-STUDIOで編集できるテキスト形式の厳密に検証される設定）。同じエンジンがAUDIO-DSPの変調器にも使われ、そちらでシミュレーション確認されています。このノードはまだ副搬送波を生成せず、ラジオ受信機で復号した例はありません。設定はサーバーから命令rds.applyとして受け取ることもできます（模擬ノードで確認）。MQTTでこれを受信するファームウェアは、基板で動かしたことがありません。",
        "目前已有（仅在 PC 上测试过）：三种数据配置，以及以锁定副本形式引入的 AUDIO-DSP 的 RDS 引擎（0A、2A、4A、14A 和 14B 组、调度器，以及经过严格校验、可由 NEXUSWAVE-STUDIO 编辑的文本格式设置）。同一引擎为 AUDIO-DSP 的调制器供数，已在那里通过仿真验证；本节点尚不生成副载波，也尚未有无线电接收机解码过。设置也可以作为 rds.apply 指令从服务器下发（已在模拟节点上测试）；通过 MQTT 接收它的固件从未在电路板上运行过。",
        "Hoje tem, experimentado apenas com testes no PC: os três perfis de dados e o motor RDS do AUDIO-DSP como cópia bloqueada (grupos 0A, 2A, 4A, 14A e 14B, um escalonador e definições com validação estrita num formato de texto que o NEXUSWAVE-STUDIO edita). O mesmo motor alimenta o modulador do AUDIO-DSP, experimentado aí em simulação; este nó ainda não gera a subportadora e nenhum recetor de rádio a descodificou. As definições também podem chegar do servidor como a ordem rds.apply, experimentada num nó simulado; o firmware que a recebe por MQTT nunca correu numa placa.",
    ],
    "NODE-TRANSMITTER-CONTROL": [
        "Today it has, tried only with host tests: the interlock state machine, a simulated power sequence with inhibit, trips and timings read from a settings file, and the answers to the orders of the server (ACK or NACK, then done or failed), with starting behind a local permission that is off by default. The firmware drives no device and speaks to no transmitter.",
        "Hoy tiene, probado solo con pruebas en el PC: la máquina de estados de enclavamientos, una secuencia de potencia simulada con inhibición, disparos y tiempos leídos de un fichero de ajustes, y las respuestas a las órdenes del servidor (ACK o NACK y después hecha o fallida), con el arranque tras un permiso local apagado por defecto. El firmware no gobierna ningún dispositivo ni habla con ningún transmisor.",
        "Heute gibt es, nur mit Tests am PC erprobt: den Zustandsautomaten der Verriegelungen, eine simulierte Einschaltfolge mit Sperre, Abschaltungen und Zeiten aus einer Einstellungsdatei und die Antworten auf die Befehle des Servers (ACK oder NACK, danach erledigt oder fehlgeschlagen), wobei das Starten eine ab Werk ausgeschaltete örtliche Freigabe braucht. Die Firmware steuert kein Gerät und spricht mit keinem Sender.",
        "Aujourd'hui il y a, essayé uniquement avec des tests sur PC : la machine à états des verrouillages, une séquence de puissance simulée avec inhibition, déclenchements et temps lus dans un fichier de réglages, et les réponses aux ordres du serveur (ACK ou NACK, puis terminé ou échoué), le démarrage exigeant une autorisation locale désactivée par défaut. Le micrologiciel ne commande aucun appareil et ne parle à aucun émetteur.",
        "Oggi ci sono, provati solo con test su PC: la macchina a stati degli interblocchi, una sequenza di potenza simulata con inibizione, scatti e tempi letti da un file di impostazioni e le risposte ai comandi del server (ACK o NACK, poi eseguito o fallito), con l'avvio subordinato a un permesso locale spento in origine. Il firmware non comanda alcun dispositivo e non dialoga con alcun trasmettitore.",
        "現在あるもの（PC上のテストでのみ確認）: インターロックの状態機械、抑止・遮断・設定ファイルから読む時間を持つ模擬電源シーケンス、サーバーの命令への応答（ACKまたはNACK、その後に完了または失敗）。起動には初期状態がオフのローカル許可が必要です。ファームウェアは機器を駆動せず、送信機とも通信しません。",
        "目前已有（仅在 PC 上测试过）：联锁状态机、带禁止与跳闸且时序来自设置文件的模拟上电序列，以及对服务器命令的应答（先 ACK 或 NACK，再报告完成或失败）；启动还需要默认关闭的本地许可。固件不驱动任何设备，也不与任何发射机通信。",
        "Hoje tem, experimentado apenas com testes no PC: a máquina de estados dos encravamentos, uma sequência de potência simulada com inibição, disparos e tempos lidos de um ficheiro de definições, e as respostas às ordens do servidor (ACK ou NACK e depois concluída ou falhada), ficando o arranque dependente de uma permissão local desligada por omissão. O firmware não comanda nenhum dispositivo nem comunica com nenhum emissor.",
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
    "**Where it stands:** version 0.0.1. So far there are the first pieces of the audio chain, tried only with automated tests and in simulation; the rest of the features below are planned. Nothing has been tried on real hardware.",
    "**Dónde está:** versión 0.0.1. Por ahora hay las primeras piezas de la cadena de audio, probadas solo con pruebas automáticas y en simulación; el resto de las funciones de abajo están previstas. Nada se ha probado en hardware real.",
    "**Stand:** Version 0.0.1. Bisher gibt es die ersten Teile der Audiokette, nur mit automatischen Tests und in der Simulation erprobt; die übrigen unten beschriebenen Funktionen sind geplant. Nichts wurde auf echter Hardware erprobt.",
    "**Où en est le projet :** version 0.0.1. Pour l'instant, il y a les premières pièces de la chaîne audio, essayées seulement avec des tests automatiques et en simulation ; les autres fonctions décrites ci-dessous sont prévues. Rien n'a été essayé sur du matériel réel.",
    "**A che punto è:** versione 0.0.1. Finora ci sono i primi pezzi della catena audio, provati solo con test automatici e in simulazione; le altre funzioni descritte sotto sono previste. Nulla è stato provato su hardware reale.",
    "**現状:** バージョン0.0.1。現時点では、オーディオチェーンの最初の部分があり、自動テストとシミュレーションでのみ確認しています。以下のその他の機能は予定です。実機では何も試していません。",
    "**现状：** 0.0.1 版本。目前已有音频链的首批部分，仅通过自动化测试和仿真验证；下述其余功能均为计划内容。尚未在真实硬件上做任何试验。",
    "**Ponto da situação:** versão 0.0.1. Por agora, existem as primeiras peças da cadeia de áudio, experimentadas apenas com testes automáticos e em simulação; as restantes funções descritas abaixo estão previstas. Nada foi experimentado em hardware real.",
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
    "**Where it stands:** version 0.0.1. So far there are first working pieces, tried only with automated tests on a PC; the rest of the features below are planned. Nothing has been tried on real hardware.",
    "**Dónde está:** versión 0.0.1. Por ahora hay unas primeras piezas que funcionan, probadas solo con pruebas automáticas en un PC; el resto de las funciones de abajo están previstas. Nada se ha probado en hardware real.",
    "**Stand:** Version 0.0.1. Bisher gibt es erste funktionierende Teile, nur mit automatischen Tests am PC erprobt; die übrigen unten beschriebenen Funktionen sind geplant. Nichts wurde auf echter Hardware erprobt.",
    "**Où en est le projet :** version 0.0.1. Pour l'instant, il y a de premières pièces qui fonctionnent, essayées seulement avec des tests automatiques sur PC ; les autres fonctions décrites ci-dessous sont prévues. Rien n'a été essayé sur du matériel réel.",
    "**A che punto è:** versione 0.0.1. Finora ci sono i primi pezzi funzionanti, provati solo con test automatici su PC; le altre funzioni descritte sotto sono previste. Nulla è stato provato su hardware reale.",
    "**現状:** バージョン0.0.1。現時点では、動作する最初の部品があり、PC上の自動テストでのみ確認しています。以下のその他の機能は予定です。実機では何も試していません。",
    "**现状：** 0.0.1 版本。目前已有首批可运行的部分，仅在 PC 上通过自动化测试验证；下述其余功能均为计划内容。尚未在真实硬件上做任何试验。",
    "**Ponto da situação:** versão 0.0.1. Por agora, há umas primeiras peças que funcionam, experimentadas apenas com testes automáticos num PC; as restantes funções descritas abaixo estão previstas. Nada foi experimentado em hardware real.",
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
        ' It has an accounts panel (sign in with an optional second factor and, by role, manage accounts, read the audit log and save or restore an encrypted backup) and an updates panel for the administrator, which needs updates switched on in the server, where they are off by default. Colour themes are chosen in the header. The accounts and updates panels have not been tried in a browser against the server, and of the themes only the brand one has been seen. An RDS editor checks the settings of a station and saves them to a file; a signed in operator, technician or administrator can also send them to an RDS node through the server. Sending has not been tried with a real node.',
        ' Tiene un panel de cuentas (inicio de sesión con segundo factor opcional y, según el rol, gestionar cuentas, leer el registro de auditoría y guardar o restaurar una copia cifrada) y un panel de actualizaciones para el administrador, que necesita las actualizaciones encendidas en el servidor, donde están apagadas por defecto. Los temas de color se eligen en la cabecera. Los paneles de cuentas y actualizaciones no se han probado en un navegador contra el servidor, y de los temas solo se ha visto el de la marca. Un editor de RDS comprueba los ajustes de una emisora y los guarda en un fichero; un operador, técnico o administrador con sesión puede además enviarlos a un nodo RDS a través del servidor. El envío no se ha probado con un nodo real.',
        ' Es gibt ein Kontenfeld (Anmeldung mit optionalem zweitem Faktor und je nach Rolle Konten verwalten, das Protokoll lesen und eine verschlüsselte Sicherung speichern oder zurückspielen) und ein Aktualisierungsfeld für den Administrator; dafür müssen die Aktualisierungen im Server eingeschaltet sein, wo sie standardmäßig aus sind. Farbthemen werden in der Kopfzeile gewählt. Konten- und Aktualisierungsfeld wurden nicht im Browser gegen den Server erprobt, und von den Themen wurde nur das Markenthema gesehen. Ein RDS-Editor prüft die Einstellungen eines Senders und speichert sie in einer Datei; ein angemeldeter Bediener, Techniker oder Administrator kann sie auch über den Server an einen RDS-Knoten senden. Das Senden wurde nicht mit einem echten Knoten erprobt.',
        " Elle a un panneau des comptes (connexion avec second facteur facultatif et, selon le rôle, gestion des comptes, lecture du journal d'audit, sauvegarde ou restauration chiffrée) et un panneau des mises à jour pour l'administrateur, qui exige que les mises à jour soient activées sur le serveur, où elles sont désactivées par défaut. Les thèmes de couleur se choisissent dans l'en-tête. Les panneaux des comptes et des mises à jour n'ont pas été essayés dans un navigateur face au serveur, et seul le thème de la marque a été vu. Un éditeur RDS vérifie les réglages d'une station et les enregistre dans un fichier ; un opérateur, technicien ou administrateur connecté peut aussi les envoyer à un nœud RDS par le serveur. L'envoi n'a pas été essayé avec un nœud réel.",
        " Ha un pannello degli account (accesso con secondo fattore facoltativo e, secondo il ruolo, gestione degli account, lettura del registro di audit, salvataggio o ripristino di un backup cifrato) e un pannello degli aggiornamenti per l'amministratore, che richiede gli aggiornamenti attivati nel server, dove sono disattivati per impostazione predefinita. I temi colore si scelgono nell'intestazione. I pannelli di account e aggiornamenti non sono stati provati in un browser con il server, e dei temi è stato visto solo quello del marchio. Un editor RDS controlla le impostazioni di un'emittente e le salva in un file; un operatore, tecnico o amministratore connesso può anche inviarle a un nodo RDS tramite il server. L'invio non è stato provato con un nodo reale.",
        'アカウントパネル（任意の二要素認証付きサインイン。権限に応じてアカウント管理、監査ログの閲覧、暗号化バックアップの保存と復元）と、管理者向けの更新パネルがあります。更新パネルを使うには、サーバー側で更新を有効にする必要があります（既定では無効）。配色テーマはヘッダーで選びます。アカウントと更新のパネルはサーバーに接続したブラウザーでは試しておらず、テーマはブランドテーマのみ表示を確認しています。RDSエディターは放送局の設定を確認してファイルに保存します。サインインした操作者、技術者、管理者は、サーバー経由でRDSノードへ送ることもできます。実際のノードでの送信は試していません。',
        '提供账户面板（登录可选双重验证；按角色管理账户、查看审计日志、保存或恢复加密备份）和面向管理员的更新面板，使用更新面板需先在服务器上开启更新（默认关闭）。配色主题在页眉中选择。账户和更新面板尚未在浏览器中与服务器联调，主题中仅查看过品牌主题。RDS 编辑器检查电台设置并保存到文件；已登录的操作员、技术员或管理员还可以通过服务器将其发送到 RDS 节点。尚未在真实节点上试过发送。',
        ' Tem um painel de contas (início de sessão com segundo fator opcional e, conforme a função, gerir contas, ler o registo de auditoria e guardar ou repor uma cópia cifrada) e um painel de atualizações para o administrador, que precisa das atualizações ligadas no servidor, onde estão desligadas por predefinição. Os temas de cor escolhem-se no cabeçalho. Os painéis de contas e de atualizações não foram experimentados num navegador com o servidor e, dos temas, só se viu o da marca. Um editor de RDS verifica as definições de uma estação e guarda-as num ficheiro; um operador, técnico ou administrador com sessão pode também enviá-las a um nó RDS através do servidor. O envio não foi experimentado com um nó real.',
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
# The newer settings of the RDS editor.
EXTRA_TODAY["STUDIO"] = [old + new for old, new in zip(EXTRA_TODAY["STUDIO"], [
    ' The editor also takes the programme type name, the country and language codes, the long programme name, RadioText Plus and a sequence of groups, and draws a preview of what was typed.',
    ' El editor admite además el nombre del tipo de programa, los códigos de país e idioma, el nombre largo, RadioText Plus y una secuencia de grupos, y dibuja una vista previa de lo escrito.',
    ' Der Editor kennt auch den Namen der Programmart, Länder- und Sprachcode, den langen Programmnamen, RadioText Plus und eine Gruppenfolge und zeichnet eine Vorschau der Eingaben.',
    " L'éditeur prend aussi le nom du type de programme, les codes de pays et de langue, le nom long, RadioText Plus et une suite de groupes, et dessine un aperçu de la saisie.",
    " L'editor accetta anche il nome del tipo di programma, i codici paese e lingua, il nome lungo, RadioText Plus e una sequenza di gruppi, e disegna un'anteprima di quanto scritto.",
    'エディターは番組種別名、国コードと言語コード、長い番組名、ラジオテキスト・プラス、グループの順序にも対応し、入力内容のプレビューを描きます。',
    '编辑器还支持节目类型名称、国家和语言代码、长节目名称、RadioText Plus 以及组顺序，并按输入内容绘制预览。',
    ' O editor aceita também o nome do tipo de programa, os códigos de país e de língua, o nome longo, o RadioText Plus e uma sequência de grupos, e desenha uma pré-visualização do que foi escrito.',
])]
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

# What was added later: appended to the sentence of each repository.
_LATEST = {
    "AUDIO-DSP": [
        ' It has a broadcast audio processor in software (automatic gain control, three-band compressor, look-ahead peak limiter, meters and named profiles; by default only the limiter is on), tried only with made-up signals on a PC.',
        ' Tiene un procesador de audio para radiodifusión por software (control automático de ganancia, compresor de tres bandas, limitador de picos con anticipación, medidores y perfiles con nombre; por defecto solo actúa el limitador), probado solo con señales inventadas en un PC.',
        ' Es hat einen Rundfunk-Audioprozessor in Software (automatische Verstärkungsregelung, Dreiband-Kompressor, vorausschauender Spitzenbegrenzer, Anzeigen und benannte Profile; ab Werk ist nur der Begrenzer an), nur mit erfundenen Signalen am PC erprobt.',
        ' Il contient un processeur audio de radiodiffusion logiciel (contrôle automatique de gain, compresseur à trois bandes, limiteur de crêtes à anticipation, indicateurs et profils nommés ; par défaut seul le limiteur agit), essayé uniquement avec des signaux inventés sur PC.',
        ' Ha un processore audio software per radiodiffusione (controllo automatico del guadagno, compressore a tre bande, limitatore di picco con anticipo, indicatori e profili con nome; in origine agisce solo il limitatore), provato solo con segnali inventati su PC.',
        'ソフトウェアの放送用オーディオプロセッサー（自動ゲイン制御、3バンドコンプレッサー、先読みピークリミッター、メーター、名前付きプロファイル。初期状態はリミッターのみ有効）もあり、PC上の模擬信号でのみ確認しています。',
        '还包含软件广播音频处理器（自动增益控制、三频段压缩器、前瞻峰值限幅器、电平表和命名配置；默认仅启用限幅器），仅在 PC 上用虚构信号验证过。',
        ' Tem um processador de áudio para radiodifusão por software (controlo automático de ganho, compressor de três bandas, limitador de picos com antecipação, medidores e perfis com nome; por omissão só atua o limitador), experimentado apenas com sinais inventados num PC.',
    ],
    "MONITORING": [
        ' A service (serve) reads the telemetry of the nodes and, on request, the audio chain of the server, and sends alarms to NEXUSWAVE-SERVER for silence, level, frequency deviation, stereo pilot, RDS injection, temperature, buffer, packet loss, clock drift and lost data; a report gives the range of each reading. Tried with simulated readings only. It can also read the readings the nodes publish over MQTT, checking the size and form of every message (off by default; a node can publish them, also off by default, and none has been tried on a board).',
        ' Un servicio (serve) lee la telemetría de los nodos y, si se pide, la cadena de audio del servidor, y envía a NEXUSWAVE-SERVER alarmas de silencio, nivel, desviación de frecuencia, piloto estéreo, inyección de RDS, temperatura, búfer, pérdida de paquetes, deriva de reloj y falta de datos; un informe da el margen de cada lectura. Probado solo con lecturas simuladas. También puede leer las lecturas que los nodos publican por MQTT, comprobando el tamaño y la forma de cada mensaje (apagado por defecto; un nodo puede publicarlas, también apagado por defecto, y ninguno se ha probado en una placa).',
        ' Ein Dienst (serve) liest die Telemetrie der Knoten und auf Wunsch die Audiokette des Servers und sendet an NEXUSWAVE-SERVER Alarme zu Stille, Pegel, Frequenzhub, Stereopilot, RDS-Einspeisung, Temperatur, Puffer, Paketverlust, Taktabweichung und fehlenden Daten; ein Bericht nennt die Spanne jedes Messwerts. Nur mit simulierten Messwerten erprobt. Er kann auch die Messwerte lesen, die die Knoten über MQTT veröffentlichen, und prüft dabei Größe und Form jeder Nachricht (standardmäßig aus; ein Knoten kann sie veröffentlichen, ebenfalls standardmäßig aus, und noch keiner wurde auf einer Platine erprobt).',
        " Un service (serve) lit la télémétrie des nœuds et, sur demande, la chaîne audio du serveur, et envoie à NEXUSWAVE-SERVER des alarmes de silence, niveau, excursion de fréquence, pilote stéréo, injection RDS, température, tampon, perte de paquets, dérive d'horloge et absence de données ; un rapport donne la plage de chaque relevé. Essayé uniquement avec des relevés simulés. Il peut aussi lire les relevés que les nœuds publient par MQTT, en vérifiant la taille et la forme de chaque message (désactivé par défaut ; un nœud peut les publier, également désactivé par défaut, et aucun n'a été essayé sur une carte).",
        " Un servizio (serve) legge la telemetria dei nodi e, su richiesta, la catena audio del server, e invia a NEXUSWAVE-SERVER allarmi di silenzio, livello, deviazione di frequenza, pilota stereo, iniezione RDS, temperatura, buffer, perdita di pacchetti, deriva del clock e mancanza di dati; un rapporto riporta l'intervallo di ogni lettura. Provato solo con letture simulate. Può anche leggere le letture che i nodi pubblicano via MQTT, controllando dimensione e forma di ogni messaggio (disattivato per impostazione predefinita; un nodo può pubblicarle, anche questo disattivato per impostazione predefinita, e nessuno è stato provato su una scheda).",
        'サービス（serve）はノードのテレメトリと、指定すればサーバーのオーディオチェーンを読み取り、無音、レベル、周波数偏移、ステレオパイロット、RDS注入量、温度、バッファ、パケット損失、クロックのずれ、データ途絶のアラームをNEXUSWAVE-SERVERに送ります。レポートは各読み値の範囲を示します。模擬の読み値でのみ確認しています。ノードがMQTTで公開する読み値を読むこともでき、各メッセージの大きさと形式を検査します（既定で無効。ノードは読み値を公開できますが、これも既定で無効で、基板で試したノードはありません）。',
        '服务（serve）读取节点遥测，并可按需读取服务器的音频链，向 NEXUSWAVE-SERVER 发送静音、电平、频偏、立体声导频、RDS 注入量、温度、缓冲区、丢包、时钟漂移和数据丢失告警；报告给出各读数的范围。仅用模拟读数验证过。也可以读取节点通过 MQTT 发布的读数，并检查每条消息的大小和格式（默认关闭；节点可以发布读数，同样默认关闭，且尚无节点在电路板上试过）。',
        ' Um serviço (serve) lê a telemetria dos nós e, a pedido, a cadeia de áudio do servidor, e envia ao NEXUSWAVE-SERVER alarmes de silêncio, nível, desvio de frequência, piloto estéreo, injeção de RDS, temperatura, buffer, perda de pacotes, desvio do relógio e falta de dados; um relatório dá o intervalo de cada leitura. Experimentado apenas com leituras simuladas. Pode também ler as leituras que os nós publicam por MQTT, verificando o tamanho e a forma de cada mensagem (desligado por predefinição; um nó pode publicá-las, também desligado por predefinição, e nenhum foi experimentado numa placa).',
    ],
    "SERVER": [
        ' It keeps the alarms that nodes and services send, with acknowledgement, and can send orders to a node over MQTT, waiting for ACK or NACK with time limits (switching RF on needs a confirmation); and the RDS settings of a station to an RDS node; tried with stand-ins only, no order has reached a real node.',
        ' Guarda las alarmas que envían los nodos y servicios, con reconocimiento, y puede enviar órdenes a un nodo por MQTT, esperando ACK o NACK con plazos (encender la RF exige confirmación); y los ajustes RDS de una emisora a un nodo RDS; probado solo con dobles, ninguna orden ha llegado a un nodo real.',
        ' Er speichert die Alarme von Knoten und Diensten mit Quittierung und kann über MQTT Befehle an einen Knoten senden, mit Zeitgrenzen für ACK oder NACK (das Einschalten von HF verlangt eine Bestätigung); und die RDS-Einstellungen eines Senders an einen RDS-Knoten; nur mit Ersatzobjekten erprobt, noch kein Befehl hat einen echten Knoten erreicht.',
        " Il conserve les alarmes envoyées par les nœuds et les services, avec acquittement, et peut envoyer des ordres à un nœud par MQTT en attendant ACK ou NACK dans des délais (la mise en marche de la RF exige une confirmation) ; ainsi que les réglages RDS d'une station à un nœud RDS ; essayé seulement avec des doublures, aucun ordre n'a atteint un nœud réel.",
        " Conserva gli allarmi inviati da nodi e servizi, con riconoscimento, e può inviare comandi a un nodo via MQTT attendendo ACK o NACK entro limiti di tempo (l'accensione della RF richiede conferma); e le impostazioni RDS di un'emittente a un nodo RDS; provato solo con sostituti, nessun comando ha raggiunto un nodo reale.",
        'ノードやサービスが送るアラームを確認操作付きで保持し、MQTTでノードに命令を送って期限内のACKまたはNACKを待つこともできます（RFをオンにするには確認が必要）。放送局のRDS設定をRDSノードへ送ることもできます。代替オブジェクトでのみ確認しており、実際のノードに命令が届いたことはありません。',
        '保存节点和服务发来的告警（支持确认），并可通过 MQTT 向节点发送命令，在时限内等待 ACK 或 NACK（开启射频需要确认）；也可将电台的 RDS 设置发送到 RDS 节点；仅用替身验证过，尚无命令到达真实节点。',
        ' Guarda os alarmes enviados por nós e serviços, com confirmação, e pode enviar ordens a um nó por MQTT, aguardando ACK ou NACK dentro de prazos (ligar a RF exige confirmação); e as definições RDS de uma estação a um nó RDS; experimentado apenas com dobles, nenhuma ordem chegou a um nó real.',
    ],
    "STUDIO": [
        ' It shows the active alarms and their history, with the title and action of each in the eight languages, and lets the roles that may do it acknowledge them. This panel has not been seen in a browser.',
        ' Muestra las alarmas activas y su historial, con el título y la acción de cada una en los ocho idiomas, y permite reconocerlas a los roles autorizados. Este panel no se ha visto en un navegador.',
        ' Es zeigt die aktiven Alarme und ihren Verlauf, mit Titel und Handlungshinweis in den acht Sprachen, und lässt berechtigte Rollen sie quittieren. Diese Ansicht wurde noch in keinem Browser gesehen.',
        " Elle montre les alarmes actives et leur historique, avec le titre et l'action de chacune en huit langues, et permet aux rôles autorisés de les acquitter. Ce panneau n'a pas été vu dans un navigateur.",
        ' Mostra gli allarmi attivi e la loro cronologia, con titolo e azione di ciascuno nelle otto lingue, e consente ai ruoli autorizzati di riconoscerli. Questo pannello non è stato visto in un browser.',
        '発生中のアラームとその履歴を、8言語のタイトルと対処とともに表示し、権限のある利用者が確認操作をできます。この画面はブラウザーでは未確認です。',
        '显示当前告警及其历史（含八种语言的标题和处理建议），并允许有权限的角色确认告警。该面板尚未在浏览器中查看过。',
        ' Mostra os alarmes ativos e o seu histórico, com o título e a ação de cada um nos oito idiomas, e permite aos papéis autorizados confirmá-los. Este painel não foi visto num navegador.',
    ],
    "CORE": [
        ' An alarm catalogue gives each code its usual severity and a title and an action in the eight languages, and an alarm can name the node it is about.',
        ' Un catálogo de alarmas da a cada código su gravedad habitual y un título y una acción en los ocho idiomas, y una alarma puede nombrar el nodo al que se refiere.',
        ' Ein Alarmkatalog gibt jedem Code seine übliche Schwere sowie Titel und Handlungshinweis in den acht Sprachen, und ein Alarm kann den betroffenen Knoten nennen.',
        " Un catalogue d'alarmes donne à chaque code sa gravité habituelle et un titre et une action en huit langues, et une alarme peut nommer le nœud concerné.",
        " Un catalogo degli allarmi dà a ogni codice la gravità abituale e un titolo e un'azione nelle otto lingue, e un allarme può indicare il nodo a cui si riferisce.",
        'アラームカタログは各コードの通常の重大度と8言語のタイトルと対処を定め、アラームは対象ノードを指定できます。',
        '告警目录为每个代码给出常用严重程度以及八种语言的标题和处理建议，告警还可指明所针对的节点。',
        ' Um catálogo de alarmes dá a cada código a sua gravidade habitual e um título e uma ação nos oito idiomas, e um alarme pode indicar o nó a que se refere.',
    ],
    "API": [
        ' It also declares the alarm routes and the routes of the orders to nodes, with their confirmation.',
        ' Declara además las rutas de alarmas y las de las órdenes a los nodos, con su confirmación.',
        ' Außerdem beschreibt er die Routen für Alarme und für Befehle an Knoten, samt Bestätigung.',
        ' Il déclare aussi les routes des alarmes et des ordres aux nœuds, avec leur confirmation.',
        ' Dichiara inoltre le rotte degli allarmi e dei comandi ai nodi, con la relativa conferma.',
        'アラームと、確認を伴うノードへの命令のルートも定義しています。',
        '还声明了告警路由以及向节点发送命令（含确认）的路由。',
        ' Declara também as rotas dos alarmes e das ordens aos nós, com a respetiva confirmação.',
    ],
}
EXTRA_TODAY.update({key: [old + new for old, new in zip(EXTRA_TODAY[key], text)] for key, text in _LATEST.items()})
# What the history of readings and the RDS path to the chain added.
_HISTORY = {
    "API": [
        ' The server contract also has the history of the readings of the nodes, with the lowest, mean and highest value of each time step and the mark of simulated readings.',
        ' El contrato del servidor tiene además el histórico de lecturas de los nodos, con el valor mínimo, medio y máximo de cada intervalo y la marca de lecturas simuladas.',
        ' Der Serververtrag enthält auch den Verlauf der Messwerte der Knoten, mit Minimum, Mittelwert und Maximum je Zeitschritt und der Kennzeichnung simulierter Werte.',
        " Le contrat du serveur décrit aussi l'historique des mesures des nœuds, avec le minimum, la moyenne et le maximum de chaque intervalle et la marque des mesures simulées.",
        ' Il contratto del server ha anche lo storico delle letture dei nodi, con il valore minimo, medio e massimo di ogni intervallo e il contrassegno delle letture simulate.',
        'サーバー契約にはノードの測定値の履歴もあり、時間刻みごとの最小値・平均値・最大値と、シミュレーション値の印が付きます。',
        '服务器契约还包含节点读数历史，给出每个时间步的最小值、平均值和最大值，并标记模拟读数。',
        ' O contrato do servidor tem também o histórico das leituras dos nós, com o valor mínimo, médio e máximo de cada intervalo e a marca das leituras simuladas.',
    ],
    "SERVER": [
        ' It keeps a history of the readings of the nodes (lowest, mean and highest value of each step) and serves it; on by default for 24 hours, with simulated readings marked; tried with made-up and simulated readings only.',
        ' Guarda un histórico de las lecturas de los nodos (mínimo, media y máximo de cada intervalo) y lo sirve; activado de fábrica durante 24 horas, con las lecturas simuladas marcadas; probado solo con lecturas inventadas y simuladas.',
        ' Er speichert einen Verlauf der Messwerte der Knoten (Minimum, Mittelwert und Maximum je Schritt) und liefert ihn aus; standardmäßig für 24 Stunden eingeschaltet, simulierte Werte sind gekennzeichnet; nur mit erfundenen und simulierten Werten erprobt.',
        ' Il conserve un historique des mesures des nœuds (minimum, moyenne et maximum de chaque intervalle) et le sert ; activé par défaut sur 24 heures, les mesures simulées étant marquées ; essayé uniquement avec des mesures inventées et simulées.',
        ' Conserva uno storico delle letture dei nodi (minimo, media e massimo di ogni intervallo) e lo fornisce; attivo per impostazione predefinita per 24 ore, con le letture simulate contrassegnate; provato solo con letture inventate e simulate.',
        'ノードの測定値の履歴（各刻みの最小値・平均値・最大値）を保存して提供します。既定で 24 時間分が有効で、シミュレーション値には印が付きます。作り物とシミュレーションの値でのみ試しています。',
        '它保存节点读数历史（每个时间步的最小值、平均值和最大值）并对外提供；默认开启，保留 24 小时，模拟读数带标记；仅用虚构和模拟读数试过。',
        ' Guarda um histórico das leituras dos nós (mínimo, média e máximo de cada intervalo) e disponibiliza-o; ligado de origem durante 24 horas, com as leituras simuladas marcadas; experimentado apenas com leituras inventadas e simuladas.',
    ],
    "STUDIO": [
        ' A History area charts the readings the server keeps of each node, over 15 minutes to 30 days, with simulated values marked and a CSV download; tried with made-up and simulated readings only.',
        ' Un área de Historial dibuja las lecturas que el servidor guarda de cada nodo, de 15 minutos a 30 días, con los valores simulados marcados y descarga en CSV; probada solo con lecturas inventadas y simuladas.',
        ' Ein Verlaufsbereich zeichnet die Messwerte, die der Server je Knoten speichert, über 15 Minuten bis 30 Tage, mit Kennzeichnung simulierter Werte und CSV-Download; nur mit erfundenen und simulierten Werten erprobt.',
        ' Une zone Historique trace les mesures que le serveur conserve pour chaque nœud, de 15 minutes à 30 jours, avec les valeurs simulées marquées et un téléchargement CSV ; essayée uniquement avec des mesures inventées et simulées.',
        " Un'area Storico traccia le letture che il server conserva di ogni nodo, da 15 minuti a 30 giorni, con i valori simulati contrassegnati e il download CSV; provata solo con letture inventate e simulate.",
        '履歴画面では、サーバーが保存した各ノードの測定値を 15 分から 30 日の範囲でグラフ表示し、シミュレーション値に印を付け、CSV をダウンロードできます。作り物とシミュレーションの値でのみ試しています。',
        '历史区域以图表显示服务器为每个节点保存的读数（15 分钟至 30 天），标记模拟值并可下载 CSV；仅用虚构和模拟读数试过。',
        ' Uma área de Histórico desenha as leituras que o servidor guarda de cada nó, de 15 minutos a 30 dias, com os valores simulados marcados e descarga em CSV; experimentada apenas com leituras inventadas e simuladas.',
    ],
    "SDK": [
        " Both clients also read that history of readings, for all the nodes or one. Both also choose how long it is kept, read the emission log, set the power timetable of a transmitter and send it a power setpoint (tried with simulated data only), switch the silence log and the live texts of the RDS of a node.",
        " Los dos clientes leen además ese histórico de lecturas, de todos los nodos o de uno. Los dos eligen además cuánto se conserva, leen el registro de emisión y configuran el horario de potencia de un transmisor y le envían una consigna de potencia (probado solo con datos simulados), activan o desactivan el registro de silencios y los textos en directo del RDS de un nodo.",
        " Beide Clients lesen außerdem diesen Messwertverlauf, für alle Knoten oder einen. Beide legen außerdem fest, wie lange er aufbewahrt wird, lesen das Sendeprotokoll und stellen den Leistungszeitplan eines Senders ein, senden ihm einen Leistungssollwert (nur mit simulierten Daten erprobt), schalten das Stilleprotokoll und die laufenden RDS-Texte eines Knotens ein.",
        " Les deux clients lisent aussi cet historique des mesures, pour tous les nœuds ou un seul. Les deux choisissent aussi sa durée de conservation, lisent le journal d'émission et règlent l'horaire de puissance d'un émetteur, lui envoient une consigne de puissance (essayé avec des données simulées seulement), activent ou non le journal des silences et les textes en direct du RDS d'un nœud.",
        " Entrambi i client leggono anche questo storico delle letture, di tutti i nodi o di uno. Entrambi scelgono anche per quanto tempo conservarlo, leggono il registro di emissione e impostano l'orario di potenza di un trasmettitore, gli inviano un valore di potenza (provato solo con dati simulati), attivano o disattivano il registro dei silenzi e i testi in diretta dell'RDS di un nodo.",
        "どちらのクライアントも、この測定値の履歴を全ノードまたは 1 ノード分読み取れます。また、履歴の保存期間の設定、送出ログの読み取り、送信機の出力タイムテーブルと出力設定値の送信（シミュレーションデータでのみ確認）、無音記録の切り替えとノードの RDS ライブテキストの設定もできます。",
        "两种客户端还可读取这一读数历史（全部节点或单个节点）。两者还可设置历史保留时长、读取播出日志，以及设置发射机的功率时间表、向其发送功率设定值（仅用模拟数据测试）、开关静音记录和节点的 RDS 实时文本。",
        " Os dois clientes leem também esse histórico de leituras, de todos os nós ou de um. Ambos escolhem também durante quanto tempo é guardado, leem o registo de emissão e configuram o horário de potência de um emissor, enviam-lhe um valor de potência (experimentado apenas com dados simulados), ligam ou desligam o registo de silêncios e os textos em direto do RDS de um nó.",
    ],
    "NODE-IP-MPX": [
        ' The node and the chain on a computer take the RDS settings sent from NEXUSWAVE-STUDIO (the order rds.apply) and put them in use in the modulator; tried with host tests and doubles, not on a board. The whole chain can also run on a computer, simulated by default, with no transmitter.',
        ' El nodo y la cadena en un ordenador aceptan los ajustes RDS enviados desde NEXUSWAVE-STUDIO (la orden rds.apply) y los ponen en uso en el modulador; probado con pruebas en el PC y dobles, no en una placa. La cadena completa puede además funcionar en un ordenador, simulada de fábrica y sin transmisor.',
        ' Der Knoten und die Kette auf einem Rechner übernehmen die aus NEXUSWAVE-STUDIO gesendeten RDS-Einstellungen (den Befehl rds.apply) und wenden sie im Modulator an; mit Tests am PC und Ersatzobjekten erprobt, nicht auf einer Platine. Die ganze Kette kann auch auf einem Rechner laufen, standardmäßig simuliert und ohne Sender.',
        " Le nœud et la chaîne sur ordinateur acceptent les réglages RDS envoyés par NEXUSWAVE-STUDIO (l'ordre rds.apply) et les appliquent dans le modulateur ; essayé avec des tests sur PC et des doublures, pas sur une carte. La chaîne complète peut aussi tourner sur un ordinateur, simulée par défaut et sans émetteur.",
        " Il nodo e la catena su un computer accettano le impostazioni RDS inviate da NEXUSWAVE-STUDIO (il comando rds.apply) e le mettono in uso nel modulatore; provato con test su PC e sostituti, non su una scheda. L'intera catena può anche funzionare su un computer, simulata per impostazione predefinita e senza trasmettitore.",
        'ノードとコンピューター上のチェーンは、NEXUSWAVE-STUDIO から送られた RDS 設定（命令 rds.apply）を受け取り、変調器に適用します。PC 上のテストと代替オブジェクトで確認しており、基板では試していません。チェーン全体はコンピューター上でも実行でき、既定はシミュレーションで、送信機は使いません。',
        '节点以及电脑上的链路接收 NEXUSWAVE-STUDIO 发来的 RDS 设置（命令 rds.apply）并在调制器中启用；用 PC 测试和替身验证过，未在电路板上试过。整条链路也可在电脑上运行，默认为仿真，不接发射机。',
        ' O nó e a cadeia num computador aceitam as definições RDS enviadas pelo NEXUSWAVE-STUDIO (a ordem rds.apply) e aplicam-nas no modulador; experimentado com testes no PC e dobles, não numa placa. A cadeia completa pode também correr num computador, simulada de origem e sem emissor.',
    ],
}
EXTRA_TODAY.update({key: [old + new for old, new in zip(EXTRA_TODAY[key], text)] for key, text in _HISTORY.items()})
EXTRA_TODAY["DOCS"] = [
        'The [user and installation manual](docs/MANUAL.md) says how to try and install what exists.',
        'El [manual de usuario e instalación](docs/MANUAL_spa.md) explica cómo probar e instalar lo que hay.',
        'Das [Benutzer- und Installationshandbuch](docs/MANUAL_deu.md) beschreibt, wie man das Vorhandene ausprobiert und installiert.',
        "Le [manuel d'utilisation et d'installation](docs/MANUAL_fra.md) explique comment essayer et installer ce qui existe.",
        "Il [manuale d'uso e di installazione](docs/MANUAL_ita.md) spiega come provare e installare ciò che esiste.",
        '[利用・導入マニュアル](docs/MANUAL_jpn.md)で、現在あるものの試し方と導入方法を説明しています。',
        '[使用与安装手册](docs/MANUAL_zho.md)说明如何试用和安装现有部分。',
        'O [manual de utilização e instalação](docs/MANUAL_por.md) explica como experimentar e instalar o que existe.',
]

# What the repositories do beyond the sentences above.
_NOW = {
    'NODE-RDS': [
        ' For the Waveshare ESP32-P4-ETH board its firmware also has the network, the settings on the serial port and signed updates (from a package or from GitHub, both off by default); it has not run on the board.',
        ' Para la placa Waveshare ESP32-P4-ETH su firmware tiene además la red, los ajustes por el puerto serie y las actualizaciones firmadas (desde un paquete o desde GitHub, las dos apagadas por defecto); no se ha ejecutado en la placa.',
        ' Für die Platine Waveshare ESP32-P4-ETH enthält die Firmware außerdem das Netzwerk, die Einstellungen über den seriellen Anschluss und signierte Aktualisierungen (aus einem Paket oder von GitHub, beide standardmäßig aus); auf der Platine lief sie noch nicht.',
        " Pour la carte Waveshare ESP32-P4-ETH, son micrologiciel contient aussi le réseau, les réglages par le port série et les mises à jour signées (depuis un paquet ou depuis GitHub, les deux désactivées par défaut) ; il n'a pas tourné sur la carte.",
        ' Per la scheda Waveshare ESP32-P4-ETH il firmware ha anche la rete, le impostazioni dalla porta seriale e gli aggiornamenti firmati (da un pacchetto o da GitHub, entrambi disattivati per impostazione predefinita); non è stato eseguito sulla scheda.',
        'Waveshare ESP32-P4-ETH ボード向けのファームウェアには、ネットワーク、シリアルポートからの設定、署名付き更新（パッケージまたは GitHub から。どちらも既定で無効）もあります。ボード上では実行していません。',
        '面向 Waveshare ESP32-P4-ETH 开发板的固件还包含网络、串口设置和签名更新（来自软件包或 GitHub，两者默认关闭）；尚未在开发板上运行。',
        ' Para a placa Waveshare ESP32-P4-ETH o seu firmware tem ainda a rede, as definições pela porta série e as atualizações assinadas (de um pacote ou do GitHub, ambas desligadas por predefinição); não foi executado na placa.',
    ],
    'NODE-MONITOR': [
        ' For the Waveshare ESP32-P4-ETH board its firmware also has the network, the settings on the serial port and signed updates (from a package or from GitHub, both off by default); it has not run on the board.',
        ' Para la placa Waveshare ESP32-P4-ETH su firmware tiene además la red, los ajustes por el puerto serie y las actualizaciones firmadas (desde un paquete o desde GitHub, las dos apagadas por defecto); no se ha ejecutado en la placa.',
        ' Für die Platine Waveshare ESP32-P4-ETH enthält die Firmware außerdem das Netzwerk, die Einstellungen über den seriellen Anschluss und signierte Aktualisierungen (aus einem Paket oder von GitHub, beide standardmäßig aus); auf der Platine lief sie noch nicht.',
        " Pour la carte Waveshare ESP32-P4-ETH, son micrologiciel contient aussi le réseau, les réglages par le port série et les mises à jour signées (depuis un paquet ou depuis GitHub, les deux désactivées par défaut) ; il n'a pas tourné sur la carte.",
        ' Per la scheda Waveshare ESP32-P4-ETH il firmware ha anche la rete, le impostazioni dalla porta seriale e gli aggiornamenti firmati (da un pacchetto o da GitHub, entrambi disattivati per impostazione predefinita); non è stato eseguito sulla scheda.',
        'Waveshare ESP32-P4-ETH ボード向けのファームウェアには、ネットワーク、シリアルポートからの設定、署名付き更新（パッケージまたは GitHub から。どちらも既定で無効）もあります。ボード上では実行していません。',
        '面向 Waveshare ESP32-P4-ETH 开发板的固件还包含网络、串口设置和签名更新（来自软件包或 GitHub，两者默认关闭）；尚未在开发板上运行。',
        ' Para a placa Waveshare ESP32-P4-ETH o seu firmware tem ainda a rede, as definições pela porta série e as atualizações assinadas (de um pacote ou do GitHub, ambas desligadas por predefinição); não foi executado na placa.',
    ],
    'NODE-TRANSMITTER-CONTROL': [
        ' For the Waveshare ESP32-P4-ETH board its firmware also has the network, the settings on the serial port and signed updates (from a package or from GitHub, both off by default); it has not run on the board.',
        ' Para la placa Waveshare ESP32-P4-ETH su firmware tiene además la red, los ajustes por el puerto serie y las actualizaciones firmadas (desde un paquete o desde GitHub, las dos apagadas por defecto); no se ha ejecutado en la placa.',
        ' Für die Platine Waveshare ESP32-P4-ETH enthält die Firmware außerdem das Netzwerk, die Einstellungen über den seriellen Anschluss und signierte Aktualisierungen (aus einem Paket oder von GitHub, beide standardmäßig aus); auf der Platine lief sie noch nicht.',
        " Pour la carte Waveshare ESP32-P4-ETH, son micrologiciel contient aussi le réseau, les réglages par le port série et les mises à jour signées (depuis un paquet ou depuis GitHub, les deux désactivées par défaut) ; il n'a pas tourné sur la carte.",
        ' Per la scheda Waveshare ESP32-P4-ETH il firmware ha anche la rete, le impostazioni dalla porta seriale e gli aggiornamenti firmati (da un pacchetto o da GitHub, entrambi disattivati per impostazione predefinita); non è stato eseguito sulla scheda.',
        'Waveshare ESP32-P4-ETH ボード向けのファームウェアには、ネットワーク、シリアルポートからの設定、署名付き更新（パッケージまたは GitHub から。どちらも既定で無効）もあります。ボード上では実行していません。',
        '面向 Waveshare ESP32-P4-ETH 开发板的固件还包含网络、串口设置和签名更新（来自软件包或 GitHub，两者默认关闭）；尚未在开发板上运行。',
        ' Para a placa Waveshare ESP32-P4-ETH o seu firmware tem ainda a rede, as definições pela porta série e as atualizações assinadas (de um pacote ou do GitHub, ambas desligadas por predefinição); não foi executado na placa.',
    ],
    'NODE-IP-MPX': [
        ' It can merge two network paths that carry the same stream, put late packets back in order and rebuild lost ones from parity (off by default), and it refuses unsafe network settings; tried only in a seeded simulation. For the Waveshare ESP32-P4-ETH board its firmware also has the network, the settings on the serial port and signed updates (from a package or from GitHub, both off by default); it has not run on the board.',
        ' Puede unir dos caminos de red que llevan el mismo flujo, reordenar los paquetes retrasados y reconstruir los perdidos con paridad (apagado por defecto), y rechaza ajustes de red inseguros; probado solo en una simulación con semilla. Para la placa Waveshare ESP32-P4-ETH su firmware tiene además la red, los ajustes por el puerto serie y las actualizaciones firmadas (desde un paquete o desde GitHub, las dos apagadas por defecto); no se ha ejecutado en la placa.',
        ' Sie kann zwei Netzwerkpfade mit demselben Datenstrom zusammenführen, verspätete Pakete wieder einordnen und verlorene aus Paritätsdaten wiederherstellen (standardmäßig aus) und weist unsichere Netzwerkeinstellungen ab; nur in einer Simulation mit festem Startwert erprobt. Für die Platine Waveshare ESP32-P4-ETH enthält die Firmware außerdem das Netzwerk, die Einstellungen über den seriellen Anschluss und signierte Aktualisierungen (aus einem Paket oder von GitHub, beide standardmäßig aus); auf der Platine lief sie noch nicht.',
        " Il peut fusionner deux chemins réseau qui transportent le même flux, remettre en ordre les paquets en retard et reconstruire les paquets perdus à partir de la parité (désactivé par défaut), et il refuse les réglages réseau dangereux ; essayé seulement en simulation à graine fixe. Pour la carte Waveshare ESP32-P4-ETH, son micrologiciel contient aussi le réseau, les réglages par le port série et les mises à jour signées (depuis un paquet ou depuis GitHub, les deux désactivées par défaut) ; il n'a pas tourné sur la carte.",
        ' Può unire due percorsi di rete che portano lo stesso flusso, rimettere in ordine i pacchetti in ritardo e ricostruire quelli persi dalla parità (disattivato per impostazione predefinita), e rifiuta impostazioni di rete non sicure; provato solo in una simulazione con seme fisso. Per la scheda Waveshare ESP32-P4-ETH il firmware ha anche la rete, le impostazioni dalla porta seriale e gli aggiornamenti firmati (da un pacchetto o da GitHub, entrambi disattivati per impostazione predefinita); non è stato eseguito sulla scheda.',
        '同じストリームを運ぶ 2 つのネットワーク経路を統合し、遅れたパケットを並べ直し、失われたパケットをパリティから復元できます（既定で無効）。安全でないネットワーク設定は拒否します。シード固定のシミュレーションでのみ確認しています。Waveshare ESP32-P4-ETH ボード向けのファームウェアには、ネットワーク、シリアルポートからの設定、署名付き更新（パッケージまたは GitHub から。どちらも既定で無効）もあります。ボード上では実行していません。',
        '它可以合并承载同一码流的两条网络路径、把迟到的数据包重新排序、用奇偶校验重建丢失的数据包（默认关闭），并拒绝不安全的网络设置；仅在固定种子的仿真中验证过。面向 Waveshare ESP32-P4-ETH 开发板的固件还包含网络、串口设置和签名更新（来自软件包或 GitHub，两者默认关闭）；尚未在开发板上运行。',
        ' Pode juntar dois caminhos de rede que transportam o mesmo fluxo, repor a ordem dos pacotes atrasados e reconstruir os perdidos a partir da paridade (desligado por predefinição), e recusa definições de rede inseguras; experimentado apenas numa simulação com semente fixa. Para a placa Waveshare ESP32-P4-ETH o seu firmware tem ainda a rede, as definições pela porta série e as atualizações assinadas (de um pacote ou do GitHub, ambas desligadas por predefinição); não foi executado na placa.',
    ],
    'FIRMWARE': [
        ' It also has the common base that the nodes copy: settings kept in two checked copies, identity and status, and signed updates (by direct package or from GitHub releases, both off by default) with rollback, plus its ESP-IDF side; none of it has run on a board.',
        ' Tiene además la base común que copian los nodos: ajustes guardados en dos copias comprobadas, identidad y estado, y actualizaciones firmadas (por paquete directo o desde releases de GitHub, las dos apagadas por defecto) con vuelta atrás, más su parte de ESP-IDF; nada de ello se ha ejecutado en una placa.',
        ' Außerdem enthält es die gemeinsame Basis, die die Knoten kopieren: Einstellungen in zwei geprüften Kopien, Identität und Zustand sowie signierte Aktualisierungen (als direktes Paket oder aus GitHub-Releases, beide standardmäßig aus) mit Rücksprung, dazu die ESP-IDF-Seite; nichts davon lief auf einer Platine.',
        " Il contient aussi la base commune que les nœuds copient : réglages conservés en deux copies vérifiées, identité et état, mises à jour signées (par paquet direct ou depuis les releases GitHub, les deux désactivées par défaut) avec retour en arrière, et sa partie ESP-IDF ; rien de cela n'a tourné sur une carte.",
        ' Ha anche la base comune che i nodi copiano: impostazioni conservate in due copie verificate, identità e stato, aggiornamenti firmati (con pacchetto diretto o dalle release di GitHub, entrambi disattivati per impostazione predefinita) con ripristino, più la parte ESP-IDF; nulla di ciò è stato eseguito su una scheda.',
        'ノードがコピーして使う共通基盤もあります。検査付きの 2 つのコピーに保存する設定、識別情報と状態、ロールバック付きの署名付き更新（直接のパッケージまたは GitHub のリリースから。どちらも既定で無効）と、その ESP-IDF 側の部分です。いずれもボード上では実行していません。',
        '它还包含供节点复制使用的公共基础：以两份经校验的副本保存的设置、身份与状态、带回滚的签名更新（直接软件包或 GitHub 发布版本，两者默认关闭），以及对应的 ESP-IDF 部分；均未在开发板上运行。',
        ' Tem ainda a base comum que os nós copiam: definições guardadas em duas cópias verificadas, identidade e estado, e atualizações assinadas (por pacote direto ou a partir das releases do GitHub, ambas desligadas por predefinição) com reposição, além da parte de ESP-IDF; nada disto foi executado numa placa.',
    ],
    'TOOLS': [
        ' It also has a sign command for the releases of the server, Studio and the local screen, and a server command that reads the health, version and nodes of a running NEXUSWAVE-SERVER.',
        ' Tiene además una orden sign para las releases del servidor, Studio y la pantalla local, y una orden server que lee la salud, la versión y los nodos de un NEXUSWAVE-SERVER en marcha.',
        ' Außerdem gibt es den Befehl sign für die Releases von Server, Studio und lokalem Bildschirm sowie den Befehl server, der Zustand, Version und Knoten eines laufenden NEXUSWAVE-SERVER liest.',
        " Ils ont aussi une commande sign pour les releases du serveur, de Studio et de l'écran local, et une commande server qui lit la santé, la version et les nœuds d'un NEXUSWAVE-SERVER en marche.",
        ' Ha anche un comando sign per le release del server, di Studio e dello schermo locale, e un comando server che legge salute, versione e nodi di un NEXUSWAVE-SERVER in esecuzione.',
        'サーバー、Studio、ローカル画面のリリースに署名する sign コマンドと、稼働中の NEXUSWAVE-SERVER の健全性、バージョン、ノードを読み取る server コマンドもあります。',
        '还提供用于服务器、Studio 和本地屏幕发布版本的 sign 命令，以及读取运行中 NEXUSWAVE-SERVER 的健康状态、版本和节点的 server 命令。',
        ' Tem ainda um comando sign para as releases do servidor, do Studio e do ecrã local, e um comando server que lê o estado de saúde, a versão e os nós de um NEXUSWAVE-SERVER em execução.',
    ],
    'UI': [
        ' It also has a node card and an alarm list, tried only with host tests and not seen in a browser.',
        ' Tiene además una tarjeta de nodo y una lista de alarmas, probadas solo con pruebas en PC y no vistas en un navegador.',
        ' Außerdem gibt es eine Knotenkarte und eine Alarmliste, nur mit Tests am PC erprobt und noch in keinem Browser gesehen.',
        " Il a aussi une carte de nœud et une liste d'alarmes, essayées seulement avec des tests sur PC et non vues dans un navigateur.",
        ' Ha anche una scheda del nodo e un elenco degli allarmi, provati solo con test su PC e non visti in un browser.',
        'ノードカードとアラーム一覧もあります。PC 上のテストでのみ確認しており、ブラウザーでは表示していません。',
        '还提供节点卡片和告警列表，仅通过 PC 上的测试验证，尚未在浏览器中查看。',
        ' Tem ainda um cartão de nó e uma lista de alarmes, experimentados apenas com testes num PC e não vistos num navegador.',
    ],
    'HARDWARE': [
        'It keeps checked lists of the external interfaces, the bench tests and the measurement records.',
        'Mantiene listas comprobadas de las interfaces externas, las pruebas de banco y los registros de medida.',
        'Es führt geprüfte Listen der externen Schnittstellen, der Prüfstandstests und der Messprotokolle.',
        'Il tient des listes vérifiées des interfaces externes, des essais au banc et des relevés de mesure.',
        'Mantiene elenchi verificati delle interfacce esterne, delle prove al banco e delle registrazioni di misura.',
        '外部インターフェース、ベンチ試験、測定記録の一覧を検査付きで管理しています。',
        '还维护经检查的外部接口、台架测试和测量记录清单。',
        'Mantém listas verificadas das interfaces externas, dos ensaios de bancada e dos registos de medição.',
    ],
}
for key, text in _NOW.items():
    EXTRA_TODAY[key] = [f"{old}{new}" if old else new.strip() for old, new in zip(EXTRA_TODAY.get(key, [""] * 8), text)]

# The main and backup chains and the shared themes.
_LEGS = {
    'CORE': [
        ' It also has a model of the main and backup chains, for simulation: the health of each leg, switching rules with locks and manual override, detection of split brain and an event log; it only selects a leg and never switches RF on.',
        ' Tiene además un modelo de las cadenas principal y de reserva, para simulación: la salud de cada rama, reglas de conmutación con bloqueos y mando manual, detección de doble activo y un registro de eventos; solo elige una rama y nunca enciende la RF.',
        ' Außerdem gibt es ein Modell der Haupt- und Reservekette für die Simulation: Zustand jedes Zweigs, Umschaltregeln mit Sperren und manuellem Eingriff, Erkennung von Split-Brain und ein Ereignisprotokoll; es wählt nur einen Zweig und schaltet nie HF ein.',
        " Il a aussi un modèle des chaînes principale et de secours, pour la simulation : l'état de chaque branche, des règles de commutation avec verrous et commande manuelle, la détection du double actif et un journal des événements ; il choisit seulement une branche et ne met jamais la RF en marche.",
        ' Ha anche un modello delle catene principale e di riserva, per la simulazione: lo stato di ogni ramo, regole di commutazione con blocchi e comando manuale, rilevamento del doppio attivo e un registro degli eventi; sceglie solo un ramo e non accende mai la RF.',
        'シミュレーション用の主系・予備系チェーンのモデルもあります。各系の健全性、ロックと手動操作を備えた切り替え規則、スプリットブレインの検出、イベントログを扱い、系を選ぶだけで RF をオンにすることはありません。',
        '还包含用于仿真的主备链路模型：各支路的健康状态、带锁定和手动接管的切换规则、脑裂检测和事件日志；它只选择支路，从不开启射频。',
        ' Tem ainda um modelo das cadeias principal e de reserva, para simulação: o estado de cada ramo, regras de comutação com bloqueios e comando manual, deteção de duplo ativo e um registo de eventos; apenas escolhe um ramo e nunca liga a RF.',
    ],
    'API': [
        ' It declares the routes of the main and backup chains too (state, events and orders); none of these orders switches RF on.',
        ' Declara también las rutas de las cadenas principal y de reserva (estado, eventos y órdenes); ninguna de esas órdenes enciende la RF.',
        ' Er beschreibt auch die Routen der Haupt- und Reservekette (Zustand, Ereignisse und Befehle); keiner dieser Befehle schaltet HF ein.',
        ' Il déclare aussi les routes des chaînes principale et de secours (état, événements et ordres) ; aucun de ces ordres ne met la RF en marche.',
        ' Dichiara anche le rotte delle catene principale e di riserva (stato, eventi e comandi); nessuno di questi comandi accende la RF.',
        '主系・予備系チェーンのルート（状態、イベント、命令）も定義しています。これらの命令が RF をオンにすることはありません。',
        '还声明了主备链路的路由（状态、事件和命令）；这些命令都不会开启射频。',
        ' Declara também as rotas das cadeias principal e de reserva (estado, eventos e ordens); nenhuma dessas ordens liga a RF.',
    ],
    'SERVER': [
        ' It also answers the routes of the main and backup chains, on a simulated chain only; an order only selects a leg and never switches RF on.',
        ' Responde además a las rutas de las cadenas principal y de reserva, solo sobre una cadena simulada; una orden solo elige una rama y nunca enciende la RF.',
        ' Er beantwortet auch die Routen der Haupt- und Reservekette, nur für eine simulierte Kette; ein Befehl wählt nur einen Zweig und schaltet nie HF ein.',
        ' Il répond aussi aux routes des chaînes principale et de secours, sur une chaîne simulée seulement ; un ordre choisit seulement une branche et ne met jamais la RF en marche.',
        ' Risponde anche alle rotte delle catene principale e di riserva, solo su una catena simulata; un comando sceglie solo un ramo e non accende mai la RF.',
        '主系・予備系チェーンのルートにも応答しますが、対象はシミュレートされたチェーンのみです。命令は系を選ぶだけで、RF をオンにすることはありません。',
        '它还响应主备链路的路由，但仅针对仿真链路；命令只选择支路，从不开启射频。',
        ' Responde também às rotas das cadeias principal e de reserva, apenas sobre uma cadeia simulada; uma ordem só escolhe um ramo e nunca liga a RF.',
    ],
    'SDK': [
        ' Both also have the calls for the main and backup chains, which only select a leg.',
        ' Los dos tienen además las llamadas de las cadenas principal y de reserva, que solo eligen una rama.',
        ' Beide haben auch die Aufrufe für die Haupt- und Reservekette, die nur einen Zweig wählen.',
        ' Les deux ont aussi les appels des chaînes principale et de secours, qui choisissent seulement une branche.',
        ' Entrambi hanno anche le chiamate per le catene principale e di riserva, che scelgono solo un ramo.',
        'どちらにも主系・予備系チェーン用の呼び出しがあり、系を選ぶだけです。',
        '两者还提供主备链路的调用，仅用于选择支路。',
        ' Ambos têm ainda as chamadas das cadeias principal e de reserva, que apenas escolhem um ramo.',
    ],
    'NETWORK': [
        ' It also gives the link state of one leg of a main and backup chain, tried with injected faults on a simulated channel. Two programs can also exchange announcements over TLS with a certificate on both sides, off unless it is configured; tried between two processes on one computer.',
        ' Da además el estado del enlace de una rama de una cadena principal y de reserva, probado con fallos inyectados en un canal simulado. Además, dos programas pueden intercambiar anuncios por TLS con certificado en los dos lados, apagado mientras no se configure; probado entre dos procesos en un mismo ordenador.',
        ' Außerdem liefert es den Verbindungszustand eines Zweigs einer Haupt- und Reservekette, mit eingespeisten Fehlern auf einem simulierten Kanal erprobt. Außerdem können zwei Programme Ankündigungen über TLS mit Zertifikat auf beiden Seiten austauschen, ausgeschaltet, solange es nicht konfiguriert ist; zwischen zwei Prozessen auf einem Rechner erprobt.',
        " Il donne aussi l'état de la liaison d'une branche d'une chaîne principale et de secours, essayé avec des pannes injectées sur un canal simulé. Deux programmes peuvent aussi échanger des annonces par TLS avec un certificat des deux côtés, désactivé tant que rien n'est configuré ; essayé entre deux processus sur un même ordinateur.",
        ' Fornisce anche lo stato del collegamento di un ramo di una catena principale e di riserva, provato con guasti iniettati su un canale simulato. Due programmi possono inoltre scambiarsi annunci su TLS con un certificato su entrambi i lati, disattivato finché non viene configurato; provato tra due processi sullo stesso computer.',
        '主系・予備系チェーンの片方の系のリンク状態も返します。シミュレートした通信路に障害を注入して確認しています。また、2つのプログラムは双方に証明書を使うTLSで通知をやり取りできます。設定しない限り無効で、1台のコンピューター上の2プロセス間で確認しています。',
        '还提供主备链路中某一支路的链接状态，已在仿真信道上注入故障进行验证。两个程序还可以通过双方都带证书的 TLS 交换通告，未配置时保持关闭；仅在一台计算机上的两个进程之间测试过。',
        ' Dá ainda o estado da ligação de um ramo de uma cadeia principal e de reserva, experimentado com falhas injetadas num canal simulado. Além disso, dois programas podem trocar anúncios por TLS com certificado dos dois lados, desligado enquanto não for configurado; experimentado entre dois processos no mesmo computador.',
    ],
    'UI': [
        ' It also holds the colour themes shared with Studio (the brand one, seven more families and two of high contrast) and their selector; not tried with a screen reader.',
        ' Contiene además los temas de color compartidos con Studio (el de la marca, siete familias más y dos de alto contraste) y su selector; no se ha probado con un lector de pantalla.',
        ' Außerdem enthält es die mit Studio geteilten Farbthemen (das Markenthema, sieben weitere Familien und zwei mit hohem Kontrast) samt Auswahl; mit einem Screenreader nicht erprobt.',
        " Il contient aussi les thèmes de couleur partagés avec Studio (celui de la marque, sept autres familles et deux à contraste élevé) et leur sélecteur ; non essayé avec un lecteur d'écran.",
        ' Contiene anche i temi colore condivisi con Studio (quello del marchio, altre sette famiglie e due ad alto contrasto) e il loro selettore; non provato con un lettore di schermo.',
        'Studio と共有する配色テーマ（ブランドテーマ、ほかに 7 系統、高コントラスト 2 種）と選択部品もあります。スクリーンリーダーでは確認していません。',
        '还包含与 Studio 共享的配色主题（品牌主题、另外七个系列和两个高对比度主题）及其选择器；尚未用屏幕阅读器验证。',
        ' Contém ainda os temas de cor partilhados com o Studio (o da marca, mais sete famílias e dois de alto contraste) e o respetivo seletor; não experimentado com um leitor de ecrã.',
    ],
}
for key, text in _LEGS.items():
    EXTRA_TODAY[key] = [f"{old}{new}" if old else new.strip() for old, new in zip(EXTRA_TODAY.get(key, [""] * 8), text)]

# The side of a node in the SDK.
_NODE_SIDE = [
    ' Both also have the side of a node: its messages, alarms and chain status, the orders sent to it and their answers, and the MQTT topics; the library carries out no order. The orders are tried with a stand-in broker.',
    ' Los dos tienen también la parte del nodo: sus mensajes, alarmas y estado de la cadena, las órdenes que se le envían y sus respuestas, y los topics MQTT; la librería no ejecuta ninguna orden. Las órdenes se prueban con un broker de pruebas.',
    ' Beide haben auch die Seite eines Knotens: seine Nachrichten, Alarme und den Kettenzustand, die an ihn gesendeten Befehle und deren Antworten sowie die MQTT-Topics; die Bibliothek führt keinen Befehl aus. Die Befehle sind mit einem Ersatz-Broker erprobt.',
    " Les deux ont aussi le côté d'un nœud : ses messages, ses alarmes et l'état de sa chaîne, les ordres qu'il reçoit et leurs réponses, et les topics MQTT ; la bibliothèque n'exécute aucun ordre. Les ordres sont essayés avec un broker de substitution.",
    ' Entrambi hanno anche il lato del nodo: i suoi messaggi, gli allarmi e lo stato della catena, i comandi che riceve e le loro risposte, e i topic MQTT; la libreria non esegue alcun comando. I comandi sono provati con un broker sostitutivo.',
    'どちらにもノード側の機能があります。ノードのメッセージ、アラーム、チェーンの状態、ノードに送られる命令とその応答、MQTT トピックを扱いますが、ライブラリは命令を実行しません。命令は代役のブローカーで試験しています。',
    '两者还提供节点侧功能：节点的消息、告警和链路状态、发给节点的命令及其应答，以及 MQTT 主题；该库不执行任何命令。命令通过替身代理进行测试。',
    ' Ambos têm ainda o lado do nó: as suas mensagens, alarmes e estado da cadeia, as ordens que recebe e as respetivas respostas, e os tópicos MQTT; a biblioteca não executa nenhuma ordem. As ordens são experimentadas com um broker de substituição.',
]
EXTRA_TODAY["SDK"] = [f"{old}{new}" for old, new in zip(EXTRA_TODAY["SDK"], _NODE_SIDE)]

# Live RDS, power timetable, history setting, emission log, simulated readings of the nodes and network audio.
_RECENT = {
    "SERVER": [
        ' In simulation it also has the live texts of the RDS of a node (station names and RadioTexts in turn, data from outside sources and a weekly timetable), a power timetable of a transmitter and an emission log of which source and profile were selected and why; how long the history is kept can be changed while it runs, up to 720 hours. The live texts and the power timetable are off until turned on, sending the level to a node is a separate switch, off by default, and nothing here switches RF on. No real node or receiver has been tried.',
        ' En simulación tiene además los textos en directo del RDS de un nodo (nombres de emisora y RadioText por turnos, datos de fuentes externas y un horario semanal), un horario de potencia de un transmisor y un registro de emisión con la fuente y el perfil elegidos y por qué; el tiempo que se guarda el histórico se puede cambiar en marcha, hasta 720 horas. Los textos en directo y el horario de potencia están apagados hasta que se encienden, el envío del nivel a un nodo es un interruptor aparte, apagado por defecto, y nada de esto enciende la RF. No se ha probado con ningún nodo ni receptor real.',
        ' In der Simulation gibt es außerdem die laufenden RDS-Texte eines Knotens (Sendernamen und RadioTexte im Wechsel, Daten aus externen Quellen und ein Wochenzeitplan), einen Leistungszeitplan eines Senders und ein Sendeprotokoll, welche Quelle und welches Profil gewählt waren und warum; die Aufbewahrungsdauer des Verlaufs lässt sich im laufenden Betrieb ändern, bis 720 Stunden. Die laufenden Texte und der Leistungszeitplan sind aus, bis man sie einschaltet, das Senden des Pegels an einen Knoten ist ein eigener Schalter, ab Werk aus, und nichts davon schaltet HF ein. Mit keinem echten Knoten oder Empfänger erprobt.',
        " En simulation, il a aussi les textes en direct du RDS d'un nœud (noms de station et RadioText à tour de rôle, données de sources extérieures et un horaire hebdomadaire), un horaire de puissance d'un émetteur et un journal d'émission indiquant la source et le profil choisis et pourquoi ; la durée de conservation de l'historique se change en marche, jusqu'à 720 heures. Les textes en direct et l'horaire de puissance sont désactivés tant qu'on ne les active pas, l'envoi du niveau à un nœud est un interrupteur à part, désactivé par défaut, et rien de cela ne met la RF en marche. Aucun nœud ni récepteur réel n'a été essayé.",
        " In simulazione ha anche i testi in diretta dell'RDS di un nodo (nomi dell'emittente e RadioText a turno, dati da fonti esterne e un orario settimanale), un orario di potenza di un trasmettitore e un registro di emissione con la sorgente e il profilo scelti e il perché; la durata dello storico si può cambiare mentre è in funzione, fino a 720 ore. I testi in diretta e l'orario di potenza sono spenti finché non vengono attivati, l'invio del livello a un nodo è un interruttore a parte, spento per impostazione predefinita, e nulla di ciò accende la RF. Non è stato provato alcun nodo o ricevitore reale.",
        'シミュレーションでは、ノードの RDS ライブテキスト（放送局名とラジオテキストの切り替え、外部ソースのデータ、週間タイムテーブル）、送信機の出力タイムテーブル、どのソースとプロファイルがなぜ選ばれたかの送出ログもあります。履歴の保存期間は稼働中に最大 720 時間まで変更できます。ライブテキストと出力タイムテーブルは有効にするまでオフで、ノードへのレベル送信は別のスイッチで既定はオフであり、RF をオンにすることはありません。実際のノードや受信機では試していません。',
        '在仿真中还提供节点的 RDS 实时文本（台名与 RadioText 轮换、来自外部数据源的数据和每周时间表）、发射机的功率时间表，以及记录所选音源和配置及其原因的播出日志；历史保留时长可在运行中更改，最长 720 小时。实时文本和功率时间表在开启前保持关闭，向节点发送功率值是一个单独的开关，默认关闭，且不会开启射频。尚未在任何真实节点或接收机上试过。',
        ' Em simulação tem também os textos em direto do RDS de um nó (nomes da estação e RadioText à vez, dados de fontes externas e um horário semanal), um horário de potência de um emissor e um registo de emissão com a fonte e o perfil escolhidos e porquê; o tempo de conservação do histórico pode ser alterado em funcionamento, até 720 horas. Os textos em direto e o horário de potência estão desligados até serem ligados, o envio do nível a um nó é um interruptor à parte, desligado por predefinição, e nada disto liga a RF. Não foi experimentado com nenhum nó nem recetor real.',
    ],
    "STUDIO": [
        ' It has a power timetable in a Transmitter area, an RDS editor with five profiles (Basic to Complete, and RDS2) and, from the Advanced one, the live texts of a node, an emission page with the switch to a reserve source on silence (off until switched on) and the emission log with CSV download, and the setting of how long the server keeps the history. All of it works on the simulation only and needs a NEXUSWAVE-SERVER with those routes.',
        ' Tiene un horario de potencia en un área de Transmisor, un editor de RDS con cinco perfiles, de Básico a Completo y RDS2, y desde el Avanzado los textos en directo de un nodo, una página de emisión con el cambio a una fuente de reserva ante silencio (apagado hasta que se enciende) y el registro de emisión con descarga en CSV, y el ajuste de cuánto guarda el servidor el histórico. Todo funciona solo sobre la simulación y necesita un NEXUSWAVE-SERVER con esas rutas.',
        ' Es gibt einen Leistungszeitplan in einem Senderbereich, einen RDS-Editor mit fünf Profilen von Basis bis Vollständig sowie RDS2 und ab Fortgeschritten die laufenden Texte eines Knotens, eine Sendeseite mit dem Wechsel auf eine Reservequelle bei Stille (aus, bis man ihn einschaltet) und dem Sendeprotokoll mit CSV-Download sowie die Einstellung, wie lange der Server den Verlauf speichert. All das arbeitet nur mit der Simulation und braucht einen NEXUSWAVE-SERVER mit diesen Routen.',
        " Elle a un horaire de puissance dans une zone Émetteur, un éditeur RDS à cinq profils, de Basique à Complet et RDS2, et à partir du profil Avancé les textes en direct d'un nœud, une page d'émission avec le passage sur une source de secours en cas de silence (désactivé tant qu'on ne l'active pas) et le journal d'émission avec téléchargement CSV, ainsi que le réglage de la durée de conservation de l'historique par le serveur. Tout cela ne fonctionne que sur la simulation et demande un NEXUSWAVE-SERVER avec ces routes.",
        " Ha un orario di potenza in un'area Trasmettitore, un editor RDS con cinque profili, da Base a Completo e RDS2, e dal profilo Avanzato i testi in diretta di un nodo, una pagina di emissione con il passaggio a una sorgente di riserva in caso di silenzio (spento finché non viene attivato) e il registro di emissione con download CSV, e l'impostazione di per quanto il server conserva lo storico. Tutto funziona solo sulla simulazione e richiede un NEXUSWAVE-SERVER con quelle rotte.",
        '送信機画面には出力タイムテーブルがあり、基本から完全までと RDS2 の 5 つのプロファイルを持つ RDS エディター（上級以上ではノードのライブテキストも）、無音時に予備ソースへ切り替える設定（有効にするまでオフ）と CSV をダウンロードできる送出ログの画面、サーバーが履歴を保存する期間の設定もあります。いずれもシミュレーションでのみ動作し、これらのルートを持つ NEXUSWAVE-SERVER が必要です。',
        '在发射机区域提供功率时间表；RDS 编辑器有从基础到完整以及 RDS2 的五种配置，自高级配置起可编辑节点的实时文本；播出页面包含静音时切换到备用音源的开关（开启前保持关闭）和可下载 CSV 的播出日志；还可设置服务器保留历史的时长。以上功能仅基于仿真运行，并需要带有这些路由的 NEXUSWAVE-SERVER。',
        ' Tem um horário de potência numa área de Emissor, um editor de RDS com cinco perfis, de Básico a Completo e RDS2, e a partir do Avançado os textos em direto de um nó, uma página de emissão com a passagem para uma fonte de reserva em caso de silêncio (desligada até ser ligada) e o registo de emissão com descarga em CSV, e a definição de quanto tempo o servidor guarda o histórico. Tudo funciona apenas sobre a simulação e precisa de um NEXUSWAVE-SERVER com essas rotas.',
    ],
    "API": [
        ' It also declares the live texts of the RDS of a node, the order rds.apply, the power timetable of a transmitter (simulation only), how long the history is kept, the emission log and, on request, the level meters of the chain.',
        ' Declara además los textos en directo del RDS de un nodo, la orden rds.apply, el horario de potencia de un transmisor (solo simulación), cuánto se guarda el histórico, el registro de emisión y, a petición, los medidores de nivel de la cadena.',
        ' Außerdem beschreibt er die laufenden RDS-Texte eines Knotens, den Befehl rds.apply, den Leistungszeitplan eines Senders (nur Simulation), die Aufbewahrungsdauer des Verlaufs, das Sendeprotokoll und auf Anfrage die Pegelanzeigen der Kette.',
        " Il déclare aussi les textes en direct du RDS d'un nœud, l'ordre rds.apply, l'horaire de puissance d'un émetteur (simulation seulement), la durée de conservation de l'historique, le journal d'émission et, sur demande, les indicateurs de niveau de la chaîne.",
        " Dichiara inoltre i testi in diretta dell'RDS di un nodo, il comando rds.apply, l'orario di potenza di un trasmettitore (solo simulazione), la durata dello storico, il registro di emissione e, su richiesta, i misuratori di livello della catena.",
        'ノードの RDS ライブテキスト、命令 rds.apply、送信機の出力タイムテーブル（シミュレーションのみ）、履歴の保存期間、送出ログ、そして要求時にはチェーンのレベルメーターも定義しています。',
        '还声明了节点的 RDS 实时文本、rds.apply 命令、发射机的功率时间表（仅模拟）、历史保留时长、播出日志，以及按需提供的链路电平表。',
        ' Declara também os textos em direto do RDS de um nó, a ordem rds.apply, o horário de potência de um emissor (apenas simulação), o tempo de conservação do histórico, o registo de emissão e, a pedido, os medidores de nível da cadeia.',
    ],
    "AUDIO-DSP": [
        ' The RDS engine also takes a list of station names, each sent a number of times, and can change the RadioText without flipping its A/B flag.',
        ' El motor RDS admite además una lista de nombres de emisora, cada uno enviado varias veces, y puede cambiar el RadioText sin invertir su marca A/B.',
        ' Die RDS-Engine nimmt außerdem eine Liste von Sendernamen an, jeder mit seiner Anzahl an Wiederholungen, und kann den RadioText ändern, ohne das A/B-Kennzeichen umzuschalten.',
        " Le moteur RDS accepte aussi une liste de noms de station, chacun envoyé un certain nombre de fois, et peut changer le RadioText sans basculer son drapeau A/B.",
        ' Il motore RDS accetta anche un elenco di nomi dell\'emittente, ciascuno inviato un certo numero di volte, e può cambiare il RadioText senza invertire il flag A/B.',
        'RDS エンジンは、送信回数を指定した放送局名の一覧にも対応し、A/B フラグを反転せずにラジオテキストを変更できます。',
        'RDS 引擎还接受一组台名（每个台名指定发送次数），并可在不翻转 A/B 标志的情况下更换 RadioText。',
        ' O motor RDS aceita também uma lista de nomes da estação, cada um enviado um certo número de vezes, e pode mudar o RadioText sem inverter a sua marca A/B.',
    ],
    "CORE": [
        ' A telemetry message can say that its values are simulated.',
        ' Un mensaje de telemetría puede decir que sus valores son simulados.',
        ' Eine Telemetrienachricht kann angeben, dass ihre Werte simuliert sind.',
        ' Un message de télémétrie peut indiquer que ses valeurs sont simulées.',
        ' Un messaggio di telemetria può dichiarare che i suoi valori sono simulati.',
        'テレメトリのメッセージには、値がシミュレーションであることを示せます。',
        '遥测消息可以标明其数值为模拟值。',
        ' Uma mensagem de telemetria pode indicar que os seus valores são simulados.',
    ],
    "FIRMWARE": [
        ' The base also lets a node raise alarms and, off by default, publish its readings over MQTT, shows the readings in a web panel with a warning when they are simulated, and keeps the settings of network audio, empty as delivered. Tried on a PC and on a simulated node against a real broker, not on a board.',
        ' La base permite además que un nodo levante alarmas y, apagado por defecto, publique sus lecturas por MQTT; enseña las lecturas en un panel web con un aviso cuando son simuladas y guarda los ajustes de audio en red, vacíos de fábrica. Probado en un PC y en un nodo simulado contra un broker real, no en una placa.',
        ' Die Basis lässt einen Knoten außerdem Alarme auslösen und, standardmäßig aus, seine Messwerte über MQTT veröffentlichen, zeigt die Messwerte in einem Webpanel mit einer Warnung, wenn sie simuliert sind, und speichert die Einstellungen für Netzwerk-Audio, ab Werk leer. Am PC und an einem simulierten Knoten gegen einen echten Broker erprobt, nicht auf einer Platine.',
        " La base permet aussi à un nœud de lever des alarmes et, désactivé par défaut, de publier ses mesures par MQTT ; elle montre les mesures dans un panneau web avec un avertissement lorsqu'elles sont simulées et conserve les réglages de l'audio en réseau, vides à la livraison. Essayé sur PC et sur un nœud simulé face à un vrai broker, pas sur une carte.",
        ' La base consente inoltre a un nodo di generare allarmi e, disattivato per impostazione predefinita, di pubblicare le letture via MQTT; mostra le letture in un pannello web con un avviso quando sono simulate e conserva le impostazioni dell\'audio di rete, vuote alla consegna. Provato su PC e su un nodo simulato con un broker reale, non su una scheda.',
        'この基盤により、ノードはアラームを発報でき、読み値を MQTT で公開することもできます（既定で無効）。読み値は Web パネルに表示され、シミュレーションの場合は警告が出ます。ネットワーク音声の設定も保持し、出荷時は空です。PC と、実際のブローカーに接続した模擬ノードで確認しており、基板では試していません。',
        '该基础还让节点能够发出告警，并可通过 MQTT 发布读数（默认关闭）；读数显示在网页面板中，模拟读数会有醒目提示；同时保存网络音频设置，出厂为空。仅在 PC 和连接真实代理的模拟节点上测试过，未在电路板上试过。',
        ' A base permite ainda que um nó levante alarmes e, desligado por predefinição, publique as suas leituras por MQTT; mostra as leituras num painel web com um aviso quando são simuladas e guarda as definições de áudio em rede, vazias de origem. Experimentado num PC e num nó simulado contra um broker real, não numa placa.',
    ],
    "NODE-AUDIO-PROCESSOR": [
        ' On the chip it can also give SIMULATED readings (source in use, level of both sources, source changes), off at every start and switched on from the serial port; they are shown in the web panel and, when a period is set, published over MQTT, always marked as simulated.',
        ' En el chip puede además dar lecturas SIMULADAS (fuente en uso, nivel de las dos fuentes, cambios de fuente), apagadas en cada arranque y encendidas desde el puerto serie; se ven en el panel web y, si se fija un periodo, se publican por MQTT, siempre marcadas como simuladas.',
        ' Auf dem Chip kann er außerdem SIMULIERTE Messwerte liefern (verwendete Quelle, Pegel beider Quellen, Quellenwechsel), bei jedem Start aus und über den seriellen Anschluss eingeschaltet; sie erscheinen im Webpanel und werden, wenn ein Intervall gesetzt ist, über MQTT veröffentlicht, immer als simuliert gekennzeichnet.',
        " Sur la puce, il peut aussi donner des mesures SIMULÉES (source utilisée, niveau des deux sources, changements de source), désactivées à chaque démarrage et activées depuis le port série ; elles s'affichent dans le panneau web et, si une période est fixée, sont publiées par MQTT, toujours marquées comme simulées.",
        ' Sul chip può anche fornire letture SIMULATE (sorgente in uso, livello delle due sorgenti, cambi di sorgente), spente a ogni avvio e attivate dalla porta seriale; compaiono nel pannello web e, se è impostato un periodo, sono pubblicate via MQTT, sempre contrassegnate come simulate.',
        'チップ上では、シミュレーションの読み値（使用中のソース、両ソースのレベル、ソースの切り替え）も出せます。起動のたびにオフになり、シリアルポートから有効にします。Web パネルに表示し、周期を設定すれば MQTT で公開します。常にシミュレーションと表示されます。',
        '芯片上还可给出模拟读数（当前音源、两个音源的电平、音源切换），每次启动时关闭，需从串口开启；读数显示在网页面板中，设定周期后通过 MQTT 发布，并始终标记为模拟。',
        ' No chip pode também dar leituras SIMULADAS (fonte em uso, nível das duas fontes, mudanças de fonte), desligadas em cada arranque e ligadas pela porta série; aparecem no painel web e, se houver um período definido, são publicadas por MQTT, sempre marcadas como simuladas.',
    ],
    "NODE-MONITOR": [
        ' On the chip it can give SIMULATED readings (audio level, peak deviation, pilot and RDS injection, silence), off at every start and switched on from the serial port; they are judged by the limits, raise alarms over MQTT, are shown in the web panel and, when a period is set, published, always marked as simulated.',
        ' En el chip puede dar lecturas SIMULADAS (nivel de audio, desviación de pico, inyección de piloto y de RDS, silencio), apagadas en cada arranque y encendidas desde el puerto serie; se juzgan con los límites, levantan alarmas por MQTT, se ven en el panel web y, si se fija un periodo, se publican, siempre marcadas como simuladas.',
        ' Auf dem Chip kann er SIMULIERTE Messwerte liefern (Audiopegel, Spitzenhub, Pilot- und RDS-Einspeisung, Stille), bei jedem Start aus und über den seriellen Anschluss eingeschaltet; sie werden mit den Grenzwerten bewertet, lösen Alarme über MQTT aus, erscheinen im Webpanel und werden bei gesetztem Intervall veröffentlicht, immer als simuliert gekennzeichnet.',
        " Sur la puce, il peut donner des mesures SIMULÉES (niveau audio, excursion de crête, injection du pilote et du RDS, silence), désactivées à chaque démarrage et activées depuis le port série ; elles sont comparées aux limites, lèvent des alarmes par MQTT, s'affichent dans le panneau web et, si une période est fixée, sont publiées, toujours marquées comme simulées.",
        ' Sul chip può fornire letture SIMULATE (livello audio, deviazione di picco, iniezione di pilota e RDS, silenzio), spente a ogni avvio e attivate dalla porta seriale; sono valutate con i limiti, generano allarmi via MQTT, compaiono nel pannello web e, se è impostato un periodo, sono pubblicate, sempre contrassegnate come simulate.',
        'チップ上では、シミュレーションの読み値（音声レベル、ピーク偏移、パイロットと RDS の注入量、無音）を出せます。起動のたびにオフになり、シリアルポートから有効にします。限界値で判定して MQTT でアラームを発報し、Web パネルに表示し、周期を設定すれば公開します。常にシミュレーションと表示されます。',
        '芯片上可给出模拟读数（音频电平、峰值频偏、导频与 RDS 注入量、静音），每次启动时关闭，需从串口开启；读数按限值判定，通过 MQTT 发出告警，显示在网页面板中，设定周期后发布，并始终标记为模拟。',
        ' No chip pode dar leituras SIMULADAS (nível de áudio, desvio de pico, injeção de piloto e de RDS, silêncio), desligadas em cada arranque e ligadas pela porta série; são avaliadas com os limites, levantam alarmes por MQTT, aparecem no painel web e, se houver um período definido, são publicadas, sempre marcadas como simuladas.',
    ],
    "NODE-RDS": [
        ' It also takes a list of station names, and its web panel shows the RDS settings the node holds.',
        ' Admite además una lista de nombres de emisora, y su panel web enseña los ajustes RDS que tiene el nodo.',
        ' Er nimmt außerdem eine Liste von Sendernamen an, und sein Webpanel zeigt die RDS-Einstellungen, die der Knoten hält.',
        " Il accepte aussi une liste de noms de station, et son panneau web montre les réglages RDS que le nœud détient.",
        " Accetta anche un elenco di nomi dell'emittente, e il suo pannello web mostra le impostazioni RDS che il nodo conserva.",
        '放送局名の一覧にも対応し、Web パネルにはノードが保持している RDS 設定が表示されます。',
        '它还接受一组台名，其网页面板显示节点当前保存的 RDS 设置。',
        ' Aceita também uma lista de nomes da estação, e o seu painel web mostra as definições RDS que o nó guarda.',
    ],
    "NODE-TRANSMITTER-CONTROL": [
        ' On the chip it can give SIMULATED transmitter readings (power, SWR, temperatures, supply and consumption), off at every start and switched on from the serial port, with limits that raise alarms over MQTT and a panel on the web; nothing is measured and no order switches RF on.',
        ' En el chip puede dar lecturas SIMULADAS del transmisor (potencia, ROE, temperaturas, alimentación y consumo), apagadas en cada arranque y encendidas desde el puerto serie, con límites que levantan alarmas por MQTT y un panel en la web; no se mide nada y ninguna orden enciende la RF.',
        ' Auf dem Chip kann er SIMULIERTE Senderwerte liefern (Leistung, SWR, Temperaturen, Versorgung und Verbrauch), bei jedem Start aus und über den seriellen Anschluss eingeschaltet, mit Grenzwerten, die Alarme über MQTT auslösen, und einem Webpanel; gemessen wird nichts, und kein Befehl schaltet HF ein.',
        " Sur la puce, il peut donner des mesures SIMULÉES de l'émetteur (puissance, ROS, températures, alimentation et consommation), désactivées à chaque démarrage et activées depuis le port série, avec des limites qui lèvent des alarmes par MQTT et un panneau web ; rien n'est mesuré et aucun ordre ne met la RF en marche.",
        ' Sul chip può fornire letture SIMULATE del trasmettitore (potenza, ROS, temperature, alimentazione e consumo), spente a ogni avvio e attivate dalla porta seriale, con limiti che generano allarmi via MQTT e un pannello web; nulla è misurato e nessun comando accende la RF.',
        'チップ上では、シミュレーションの送信機の読み値（出力、SWR、温度、電源と消費）を出せます。起動のたびにオフになり、シリアルポートから有効にします。限界値を超えると MQTT でアラームを発報し、Web パネルもあります。実測は行わず、RF をオンにする命令もありません。',
        '芯片上可给出发射机的模拟读数（功率、驻波比、温度、供电与功耗），每次启动时关闭，需从串口开启；超出限值时通过 MQTT 告警，并提供网页面板；不进行任何实测，也没有任何命令会开启射频。',
        ' No chip pode dar leituras SIMULADAS do emissor (potência, ROE, temperaturas, alimentação e consumo), desligadas em cada arranque e ligadas pela porta série, com limites que levantam alarmes por MQTT e um painel web; nada é medido e nenhuma ordem liga a RF.',
    ],
    "NODE-IP-MPX": [
        ' Toward AES67 the input also reads SDP descriptions and multicast, follows PTPv2 in software and adds a link offset, RTCP reports and announced descriptions (SAP), each with its switch, empty as delivered. Software timestamps, not the accuracy of hardware PTP; tried with host tests and on the loopback, not on a board or with AES67 equipment.',
        ' Hacia AES67, la entrada lee además descripciones SDP y multidifusión, sigue PTPv2 por software y añade un desfase de enlace, informes RTCP y descripciones anunciadas (SAP), cada cosa con su interruptor, vacío de fábrica. Marcas de tiempo por software, sin la precisión del PTP por hardware; probado con pruebas en el PC y en bucle local, no en una placa ni con equipos AES67.',
        ' In Richtung AES67 liest der Eingang außerdem SDP-Beschreibungen und Multicast, folgt PTPv2 in Software und ergänzt einen Link-Offset, RTCP-Berichte und angekündigte Beschreibungen (SAP), jeweils mit eigenem Schalter, ab Werk leer. Zeitstempel in Software, nicht die Genauigkeit von Hardware-PTP; mit Tests am PC und über die Loopback-Schnittstelle erprobt, nicht auf einer Platine oder mit AES67-Geräten.',
        " Vers AES67, l'entrée lit aussi les descriptions SDP et le multicast, suit PTPv2 en logiciel et ajoute un décalage de liaison, des rapports RTCP et des descriptions annoncées (SAP), chacun avec son interrupteur, vide à la livraison. Horodatage logiciel, sans la précision du PTP matériel ; essayé avec des tests sur PC et en boucle locale, ni sur une carte ni avec du matériel AES67.",
        " Verso AES67, l'ingresso legge anche le descrizioni SDP e il multicast, segue PTPv2 in software e aggiunge un link offset, rapporti RTCP e descrizioni annunciate (SAP), ciascuno con il proprio interruttore, vuoto alla consegna. Marcature temporali software, senza la precisione del PTP hardware; provato con test su PC e in loopback, non su una scheda né con apparecchi AES67.",
        'AES67 に向けて、入力は SDP 記述とマルチキャストも読み取り、PTPv2 にソフトウェアで追従し、リンクオフセット、RTCP レポート、告知された記述（SAP）にも対応します。それぞれにスイッチがあり、出荷時は空です。ソフトウェアのタイムスタンプのため、ハードウェア PTP の精度はありません。PC 上のテストとループバックで確認しており、基板や AES67 機器では試していません。',
        '面向 AES67，该输入还可读取 SDP 描述和组播、以软件方式跟随 PTPv2，并支持链路偏移、RTCP 报告和通告的描述（SAP），每项都有开关，出厂为空。时间戳由软件产生，达不到硬件 PTP 的精度；仅通过 PC 测试和本地回环验证，未在电路板或 AES67 设备上试过。',
        ' Em direção ao AES67, a entrada lê também descrições SDP e multicast, segue o PTPv2 por software e acrescenta um desfasamento de ligação, relatórios RTCP e descrições anunciadas (SAP), cada um com o seu interruptor, vazio de origem. Marcas temporais por software, sem a precisão do PTP por hardware; experimentado com testes no PC e em loopback, não numa placa nem com equipamento AES67.',
    ],
    "TOOLS": [
        ' Its aes67 commands send and receive audio over RTP in the form of AES67 (L16 and L24, SDP, SAP, two paths, RTCP, a PTPv2 clock in software and drift correction); every feature has a switch and everything on the network is off as delivered. Tried on the loopback only, not with AES67 equipment; see docs/AES67.md.',
        ' Sus órdenes aes67 envían y reciben audio por RTP con la forma de AES67 (L16 y L24, SDP, SAP, dos caminos, RTCP, un reloj PTPv2 por software y corrección de deriva); cada función tiene su interruptor y todo lo que usa la red viene apagado. Probado solo en bucle local, no con equipos AES67; ver docs/AES67.md.',
        ' Seine aes67-Befehle senden und empfangen Audio über RTP in der Form von AES67 (L16 und L24, SDP, SAP, zwei Pfade, RTCP, eine PTPv2-Uhr in Software und Driftkorrektur); jede Funktion hat einen Schalter, und alles, was das Netz nutzt, ist ab Werk aus. Nur über die Loopback-Schnittstelle erprobt, nicht mit AES67-Geräten; siehe docs/AES67.md.',
        " Ses commandes aes67 envoient et reçoivent l'audio sur RTP sous la forme d'AES67 (L16 et L24, SDP, SAP, deux chemins, RTCP, une horloge PTPv2 logicielle et correction de dérive) ; chaque fonction a son interrupteur et tout ce qui utilise le réseau est désactivé à la livraison. Essayé uniquement en boucle locale, pas avec du matériel AES67 ; voir docs/AES67.md.",
        ' I suoi comandi aes67 inviano e ricevono audio su RTP nella forma di AES67 (L16 e L24, SDP, SAP, due percorsi, RTCP, un orologio PTPv2 software e correzione della deriva); ogni funzione ha il suo interruttore e tutto ciò che usa la rete è spento alla consegna. Provato solo in loopback, non con apparecchi AES67; vedi docs/AES67.md.',
        'aes67 コマンドは、AES67 の形式で RTP による音声の送受信を行います（L16 と L24、SDP、SAP、2 経路、RTCP、ソフトウェアの PTPv2 クロック、ドリフト補正）。各機能にスイッチがあり、ネットワークを使うものは出荷時にすべてオフです。ループバックでのみ確認しており、AES67 機器では試していません。docs/AES67.md を参照してください。',
        '其 aes67 命令按 AES67 的形式通过 RTP 发送和接收音频（L16 与 L24、SDP、SAP、双路径、RTCP、软件 PTPv2 时钟和漂移校正）；每项功能都有开关，所有使用网络的功能出厂关闭。仅在本地回环上测试过，未与 AES67 设备试过；参见 docs/AES67.md。',
        ' Os seus comandos aes67 enviam e recebem áudio por RTP na forma do AES67 (L16 e L24, SDP, SAP, dois caminhos, RTCP, um relógio PTPv2 por software e correção de desvio); cada função tem o seu interruptor e tudo o que usa a rede vem desligado. Experimentado apenas em loopback, não com equipamento AES67; ver docs/AES67.md.',
    ],
}
for key, text in _RECENT.items():
    EXTRA_TODAY[key] = [f"{old}{new}" for old, new in zip(EXTRA_TODAY[key], text)]

# The power order of a node, the switch of the simulation in the web panel and the silences of the nodes.
_PANEL_AND_POWER = {
    "API": [
        ' The newest routes send one power setpoint to the node of a transmitter and give, in the emission log, the silences that nodes report.',
        ' Las rutas más nuevas envían una consigna de potencia al nodo de un transmisor y dan, en el registro de emisión, los silencios que informan los nodos.',
        ' Die neuesten Routen senden einen Leistungssollwert an den Knoten eines Senders und geben im Sendeprotokoll die Stillen an, die Knoten melden.',
        " Les routes les plus récentes envoient une consigne de puissance au nœud d'un émetteur et donnent, dans le journal d'émission, les silences signalés par les nœuds.",
        " Le rotte più recenti inviano un valore di potenza al nodo di un trasmettitore e riportano, nel registro di emissione, i silenzi segnalati dai nodi.",
        '最新のルートでは、送信機のノードに出力の設定値を送り、ノードが報告した無音を送出ログで取得できます。',
        '最新的路由可向发射机节点发送功率设定值，并在播出日志中给出节点上报的静音。',
        ' As rotas mais recentes enviam um valor de potência ao nó de um emissor e dão, no registo de emissão, os silêncios comunicados pelos nós.',
    ],
    "FIRMWARE": [
        ' A node with a simulation lets the signed-in administrator switch it on and off in the web panel. It also has the settings of a node that controls a transmitter: power control, off as delivered, and the maximum power, none set.',
        ' Un nodo con simulación deja que el administrador con sesión la encienda y apague en el panel web. Tiene además los ajustes de un nodo que controla un transmisor: el control de potencia, apagado de fábrica, y la potencia máxima, sin fijar.',
        ' Ein Knoten mit Simulation lässt den angemeldeten Administrator sie im Webpanel ein- und ausschalten. Außerdem gibt es die Einstellungen eines Knotens, der einen Sender steuert: die Leistungssteuerung, ab Werk aus, und die Höchstleistung, nicht gesetzt.',
        " Un nœud avec simulation permet à l'administrateur connecté de l'activer et de la désactiver dans le panneau web. Elle a aussi les réglages d\'un nœud qui commande un émetteur : la commande de puissance, désactivée à la livraison, et la puissance maximale, non définie.",
        " Un nodo con simulazione consente all'amministratore connesso di accenderla e spegnerla nel pannello web. Ha anche le impostazioni di un nodo che controlla un trasmettitore: il controllo di potenza, spento alla consegna, e la potenza massima, non impostata.",
        'シミュレーションを持つノードでは、サインインした管理者が Web パネルでオン・オフできます。送信機を制御するノードの設定もあります。出力制御は出荷時オフ、最大出力は未設定です。',
        '带仿真的节点允许已登录的管理员在网页面板中开启和关闭仿真。还包含控制发射机的节点所用设置：功率控制出厂关闭，最大功率未设定。',
        ' Um nó com simulação permite ao administrador com sessão ligá-la e desligá-la no painel web. Tem ainda as definições de um nó que controla um emissor: o controlo de potência, desligado de origem, e a potência máxima, por definir.',
    ],
    "NODE-MONITOR": [
        ' The signed-in administrator can also switch that simulation on and off in the web panel.',
        ' El administrador con sesión puede además encender y apagar esa simulación en el panel web.',
        ' Der angemeldete Administrator kann diese Simulation auch im Webpanel ein- und ausschalten.',
        " L'administrateur connecté peut aussi activer et désactiver cette simulation dans le panneau web.",
        " L'amministratore connesso può anche accendere e spegnere la simulazione nel pannello web.",
        'サインインした管理者は、このシミュレーションを Web パネルでもオン・オフできます。',
        '已登录的管理员也可以在网页面板中开启和关闭该仿真。',
        ' O administrador com sessão pode também ligar e desligar essa simulação no painel web.',
    ],
    "NODE-RDS": [
        ' The panel also shows the list of station names received and the RadioText.',
        ' El panel enseña además la lista de nombres de emisora recibida y el RadioText.',
        ' Das Panel zeigt außerdem die empfangene Liste der Sendernamen und den RadioText.',
        ' Le panneau montre aussi la liste des noms de station reçue et le RadioText.',
        " Il pannello mostra anche l'elenco ricevuto dei nomi dell'emittente e il RadioText.",
        'パネルには、受信した放送局名の一覧とラジオテキストも表示されます。',
        '面板还显示收到的台名列表和 RadioText。',
        ' O painel mostra também a lista recebida de nomes da estação e o RadioText.',
    ],
    "NODE-TRANSMITTER-CONTROL": [
        " It also takes a power order, off as delivered and never above the maximum set on the node; only the simulated transmitter has a setpoint, and with the simulation off the order is refused. The signed-in administrator can switch the simulation in the web panel.",
        ' Admite además una orden de potencia, apagada de fábrica y nunca por encima del máximo puesto en el nodo; solo el transmisor simulado tiene consigna, y con la simulación apagada la orden se rechaza. El administrador con sesión puede activar la simulación desde el panel web.',
        ' Er nimmt außerdem einen Leistungsbefehl an, ab Werk ausgeschaltet und nie über dem am Knoten eingestellten Höchstwert; nur der simulierte Sender hat einen Sollwert, und bei ausgeschalteter Simulation wird der Befehl abgelehnt. Der angemeldete Administrator kann die Simulation im Webpanel schalten.',
        " Il accepte aussi un ordre de puissance, désactivé à la livraison et jamais au-dessus du maximum réglé sur le nœud ; seul l'émetteur simulé a une consigne, et simulation désactivée l'ordre est refusé. L'administrateur connecté peut activer la simulation dans le panneau web.",
        " Accetta anche un comando di potenza, spento alla consegna e mai oltre il massimo impostato sul nodo; solo il trasmettitore simulato ha un valore impostato, e con la simulazione spenta il comando è rifiutato. L'amministratore connesso può attivare la simulazione dal pannello web.",
        '出力の命令も受け付けます。出荷時は無効で、ノードに設定した上限を超えることはありません。設定値を持つのはシミュレーションの送信機だけで、シミュレーションがオフの場合は命令を拒否します。サインインした管理者は Web パネルでシミュレーションを切り替えられます。',
        '它还接受功率命令：出厂关闭，且绝不超过节点上设定的最大值；只有模拟发射机具有设定值，仿真关闭时命令会被拒绝。已登录的管理员可以在网页面板中开关仿真。',
        ' Aceita também uma ordem de potência, desligada de origem e nunca acima do máximo definido no nó; só o emissor simulado tem um valor definido e, com a simulação desligada, a ordem é recusada. O administrador com sessão pode ligar a simulação no painel web.',
    ],
}
_PANEL_AND_POWER["SERVER"] = [
    ' A fault, an open interlock or mute hold the power level at zero; the server also takes the readings of a transmitter node and records the silences that nodes report. Tried with a simulated node only.',
    ' Un fallo, un enclavamiento abierto o el silenciado dejan el nivel de potencia en cero; el servidor recibe además las lecturas de un nodo de transmisor y anota los silencios que informan los nodos. Probado solo con un nodo simulado.',
    ' Ein Fehler, eine offene Verriegelung oder Stummschaltung halten den Leistungspegel auf null; der Server nimmt außerdem die Messwerte eines Senderknotens an und hält die von Knoten gemeldeten Stillen fest. Nur mit einem simulierten Knoten erprobt.',
    " Un défaut, un verrouillage ouvert ou la coupure maintiennent le niveau de puissance à zéro ; le serveur reçoit aussi les mesures d'un nœud d'émetteur et consigne les silences signalés par les nœuds. Essayé uniquement avec un nœud simulé.",
    ' Un guasto, un interblocco aperto o il mute tengono il livello di potenza a zero; il server riceve inoltre le letture di un nodo trasmettitore e registra i silenzi segnalati dai nodi. Provato solo con un nodo simulato.',
    '故障、インターロックの開放、ミュートがあると出力レベルはゼロに保たれます。サーバーは送信機ノードの読み値も受け取り、ノードが報告した無音を記録します。模擬ノードでのみ確認しています。',
    '出现故障、联锁断开或静音时，功率值保持为零；服务器还接收发射机节点的读数，并记录节点上报的静音。仅用模拟节点验证过。',
    ' Uma falha, um encravamento aberto ou o silenciamento mantêm o nível de potência em zero; o servidor recebe ainda as leituras de um nó de emissor e regista os silêncios comunicados pelos nós. Experimentado apenas com um nó simulado.',
]
_PANEL_AND_POWER["NODE-AUDIO-PROCESSOR"] = _PANEL_AND_POWER["NODE-MONITOR"]
for key, text in _PANEL_AND_POWER.items():
    EXTRA_TODAY[key] = [f"{old}{new}" for old, new in zip(EXTRA_TODAY[key], text)]

# The editors of the local screen.
_SCREEN_EDITORS = [
    'The screen can also change the live texts of the RDS of a node and the power timetable of a transmitter; each editor has its own switch, on as delivered, and needs the operator actions (off as delivered) and an administrator or technician account. The timetable is a simulation, as in NEXUSWAVE-SERVER, and nothing reaches a node; tried on a PC with the screen simulator and tests, not on the board.',
    'La pantalla puede además cambiar los textos en directo del RDS de un nodo y el horario de potencia de un transmisor; cada editor tiene su propio interruptor, encendido de fábrica, y necesita las acciones del operador (apagadas de fábrica) y una cuenta de administrador o técnico. El horario es una simulación, como en NEXUSWAVE-SERVER, y nada llega a un nodo; probado en un PC con el simulador de pantalla y pruebas, no en la placa.',
    'Der Bildschirm kann außerdem die laufenden RDS-Texte eines Knotens und den Leistungszeitplan eines Senders ändern; jeder Editor hat einen eigenen Schalter, ab Werk ein, und braucht die Bedieneraktionen (ab Werk aus) und ein Administrator- oder Technikerkonto. Der Zeitplan ist eine Simulation wie in NEXUSWAVE-SERVER, und nichts erreicht einen Knoten; am PC mit dem Bildschirmsimulator und Tests erprobt, nicht auf der Platine.',
    "L'écran peut aussi modifier les textes en direct du RDS d'un nœud et l'horaire de puissance d'un émetteur ; chaque éditeur a son propre interrupteur, activé à la livraison, et exige les actions de l'opérateur (désactivées à la livraison) et un compte administrateur ou technicien. L'horaire est une simulation, comme dans NEXUSWAVE-SERVER, et rien n'atteint un nœud ; essayé sur PC avec le simulateur d'écran et des tests, pas sur la carte.",
    "Lo schermo può anche modificare i testi in diretta dell'RDS di un nodo e l'orario di potenza di un trasmettitore; ogni editor ha il proprio interruttore, acceso alla consegna, e richiede le azioni dell'operatore (spente alla consegna) e un account di amministratore o tecnico. L'orario è una simulazione, come in NEXUSWAVE-SERVER, e nulla raggiunge un nodo; provato su PC con il simulatore di schermo e test, non sulla scheda.",
    '画面からは、ノードの RDS ライブテキストと送信機の出力タイムテーブルも変更できます。それぞれのエディターに専用のスイッチがあり、出荷時はオンです。使うには操作者の操作（出荷時はオフ）と、管理者または技術者のアカウントが必要です。タイムテーブルは NEXUSWAVE-SERVER と同じくシミュレーションで、ノードには何も届きません。PC 上の画面シミュレーターとテストで確認しており、基板では試していません。',
    '屏幕还可以修改节点的 RDS 实时文本和发射机的功率时间表；每个编辑器都有独立开关，出厂开启，并需要启用操作员操作（出厂关闭）以及管理员或技术员账户。时间表与 NEXUSWAVE-SERVER 中一样只是仿真，不会有任何内容到达节点；仅在 PC 上用屏幕模拟器和测试验证过，未在电路板上试过。',
    'O ecrã pode também alterar os textos em direto do RDS de um nó e o horário de potência de um emissor; cada editor tem o seu próprio interruptor, ligado de origem, e precisa das ações do operador (desligadas de origem) e de uma conta de administrador ou técnico. O horário é uma simulação, como no NEXUSWAVE-SERVER, e nada chega a um nó; experimentado num PC com o simulador de ecrã e testes, não na placa.',
]
EXTRA_TODAY["HMI-LOCAL"] = [f"{old} {new}" if old else new for old, new in zip(EXTRA_TODAY.get("HMI-LOCAL", [""] * 8), _SCREEN_EDITORS)]

# The transmitter area of Studio, the sign-in of the monitoring web page and the transmitter report of the contract.
_LAST = {
    "STUDIO": [
        ' The Transmitter area also shows what the node of a transmitter reports, sends a power setpoint by hand and says what holds the power at zero, and the Emission area keeps a silence log with CSV download; tried with made-up node messages, not with a node.',
        ' El área de Transmisor muestra además lo que informa el nodo de un transmisor, envía a mano una consigna de potencia y dice qué retiene la potencia en cero, y el área de Emisión tiene un registro de silencios con descarga en CSV; probado con mensajes de nodo inventados, no con un nodo.',
        ' Der Senderbereich zeigt außerdem, was der Knoten eines Senders meldet, sendet von Hand einen Leistungssollwert und sagt, was die Leistung auf null hält, und der Sendebereich führt ein Stilleprotokoll mit CSV-Download; mit erfundenen Knotennachrichten erprobt, nicht mit einem Knoten.',
        " La zone Émetteur montre aussi ce que rapporte le nœud d'un émetteur, envoie à la main une consigne de puissance et indique ce qui maintient la puissance à zéro, et la zone Émission tient un journal des silences avec téléchargement CSV ; essayé avec des messages de nœud inventés, pas avec un nœud.",
        " L'area Trasmettitore mostra anche ciò che riporta il nodo di un trasmettitore, invia a mano un valore di potenza e dice che cosa tiene la potenza a zero, e l'area Emissione tiene un registro dei silenzi con download CSV; provato con messaggi di nodo inventati, non con un nodo.",
        '送信機画面では、送信機ノードの報告内容の表示、出力設定値の手動送信、出力をゼロに保っている原因の表示ができ、送出画面には CSV をダウンロードできる無音ログがあります。作り物のノードメッセージで確認しており、実際のノードでは試していません。',
        '发射机区域还显示发射机节点上报的内容、手动发送功率设定值，并说明是什么使功率保持为零；播出区域提供可下载 CSV 的静音日志。仅用虚构的节点消息验证过，未接真实节点。',
        ' A área de Emissor mostra também o que o nó de um emissor comunica, envia à mão um valor de potência e diz o que mantém a potência em zero, e a área de Emissão tem um registo de silêncios com descarga em CSV; experimentado com mensagens de nó inventadas, não com um nó.',
    ],
    "MONITORING": [
        " Its web page, off as shipped, can sign people in with their account of NEXUSWAVE-SERVER and has a station tab that reads the power level, the live texts of the RDS, the silence changes and the broadcast log; the server updater can turn the page on over HTTPS. Tried on a PC and in a container, not on the board.",
        ' Su página web, apagada de fábrica, permite entrar con la cuenta de NEXUSWAVE-SERVER y tiene una pestaña de emisora que lee el nivel de potencia, los textos en directo del RDS, los cambios por silencio y el registro de emisión; el actualizador del servidor puede encender la página por HTTPS. Probado en un PC y en un contenedor, no en la placa.',
        ' Die Webseite, ab Werk aus, kann Personen mit ihrem Konto von NEXUSWAVE-SERVER anmelden und hat einen Stationsreiter, der Leistungspegel, laufende RDS-Texte, Wechsel wegen Stille und das Sendeprotokoll liest; das Aktualisierungsprogramm des Servers kann die Seite über HTTPS einschalten. Am PC und in einem Container erprobt, nicht auf der Platine.',
        " Sa page web, désactivée à la livraison, permet de se connecter avec son compte NEXUSWAVE-SERVER et a un onglet station qui lit le niveau de puissance, les textes en direct du RDS, les changements dus au silence et le journal d'émission ; l'outil de mise à jour du serveur peut activer la page en HTTPS. Essayé sur PC et dans un conteneur, pas sur la carte.",
        " La sua pagina web, spenta alla consegna, consente di accedere con l'account di NEXUSWAVE-SERVER e ha una scheda della stazione che legge il livello di potenza, i testi in diretta dell'RDS, i cambi per silenzio e il registro di emissione; l'aggiornatore del server può accendere la pagina su HTTPS. Provato su PC e in un container, non sulla scheda.",
        'Web ページ（出荷時は無効）は NEXUSWAVE-SERVER のアカウントでサインインでき、出力レベル、RDS ライブテキスト、無音による切り替え、送出ログを読む局タブがあります。サーバーの更新ツールから HTTPS でページを有効にできます。PC とコンテナーで確認しており、基板では試していません。',
        '其网页出厂关闭，可用 NEXUSWAVE-SERVER 账户登录，并有电台标签页读取功率值、RDS 实时文本、因静音发生的切换和播出日志；服务器的更新工具可以通过 HTTPS 开启该页面。仅在 PC 和容器中测试过，未在电路板上试过。',
        ' A sua página web, desligada de origem, permite entrar com a conta do NEXUSWAVE-SERVER e tem um separador da estação que lê o nível de potência, os textos em direto do RDS, as mudanças por silêncio e o registo de emissão; o atualizador do servidor pode ligar a página por HTTPS. Experimentado num PC e num contentor, não na placa.',
    ],
    "CORE": [
        ' The contract also has the report of the node of a transmitter (transmitter.status) and describes the power order to it.',
        ' El contrato tiene además el informe del nodo de un transmisor (transmitter.status) y describe la orden de potencia que se le envía.',
        ' Der Vertrag enthält außerdem die Meldung des Knotens eines Senders (transmitter.status) und beschreibt den Leistungsbefehl an ihn.',
        " Le contrat contient aussi le rapport du nœud d'un émetteur (transmitter.status) et décrit l'ordre de puissance qui lui est envoyé.",
        ' Il contratto ha anche il rapporto del nodo di un trasmettitore (transmitter.status) e descrive il comando di potenza che riceve.',
        '契約には送信機ノードの報告（transmitter.status）もあり、ノードへの出力の命令を記述しています。',
        '契约还包含发射机节点的上报消息（transmitter.status），并说明发给它的功率命令。',
        ' O contrato tem também o relatório do nó de um emissor (transmitter.status) e descreve a ordem de potência que lhe é enviada.',
    ],
}
for key, text in _LAST.items():
    EXTRA_TODAY[key] = [f"{old}{new}" for old, new in zip(EXTRA_TODAY[key], text)]

# The phone app: lock, meters, history and emission pages.
_PHONE = [
    ' It also has an optional lock with the phone, off as delivered, level meters of each node when the server gives them, the history of the readings and the emission log, read only, with a switch for each new section; simulated values are marked. Not tried on a device.',
    ' Tiene además un bloqueo opcional con el móvil, apagado de fábrica, medidores de nivel de cada nodo cuando el servidor los da, el histórico de lecturas y el registro de emisión, solo para leer, con un interruptor por cada sección nueva; los valores simulados van marcados. No se ha probado en un dispositivo.',
    ' Außerdem gibt es eine optionale Sperre über das Telefon, ab Werk aus, Pegelanzeigen je Knoten, wenn der Server sie liefert, den Verlauf der Messwerte und das Sendeprotokoll, nur zum Lesen, mit einem Schalter für jeden neuen Bereich; simulierte Werte sind gekennzeichnet. Auf keinem Gerät erprobt.',
    " Elle a aussi un verrouillage facultatif par le téléphone, désactivé à la livraison, des indicateurs de niveau de chaque nœud quand le serveur les fournit, l'historique des mesures et le journal d'émission, en lecture seule, avec un interrupteur pour chaque nouvelle section ; les valeurs simulées sont marquées. Non essayé sur un appareil.",
    " Ha anche un blocco facoltativo con il telefono, spento alla consegna, misuratori di livello di ogni nodo quando il server li fornisce, lo storico delle letture e il registro di emissione, in sola lettura, con un interruttore per ogni nuova sezione; i valori simulati sono contrassegnati. Non provato su un dispositivo.",
    '端末のロックを使う任意のロック（出荷時は無効）、サーバーが提供する場合の各ノードのレベルメーター、読み値の履歴と送出ログ（閲覧のみ）もあり、新しい各セクションにはスイッチがあります。シミュレーション値には印が付きます。実機では試していません。',
    '还提供可选的手机锁屏验证（出厂关闭）、服务器提供时各节点的电平表、读数历史和播出日志（只读），每个新板块都有开关；模拟数值带标记。尚未在设备上试过。',
    ' Tem ainda um bloqueio opcional com o telemóvel, desligado de origem, medidores de nível de cada nó quando o servidor os dá, o histórico das leituras e o registo de emissão, só de leitura, com um interruptor para cada nova secção; os valores simulados são marcados. Não foi experimentado num dispositivo.',
]
EXTRA_TODAY["ANDROID"] = [f"{old}{new}" for old, new in zip(EXTRA_TODAY["ANDROID"], _PHONE)]

# What changes on air: UECP, now playing, the timetable and the free groups of the RDS engine.
_ON_AIR = {
    "AUDIO-DSP": [
        ' Three inputs can change what is on air, all off until the settings switch them on: a part of UECP over TCP, now playing lines over TCP or from a file, and a timetable of programmes; it also sends free format groups and announces open data applications (docs/LIVE.md). Tried with host tests on a PC only; nothing here transmits. It also has traffic messages (TMC) and emergency warnings (EWS), both off from the factory and not tried with any receiver (docs/TMC_EWS.md).',
        ' Tres entradas pueden cambiar lo que sale al aire, todas apagadas hasta que los ajustes las encienden: una parte de UECP por TCP, líneas de lo que está sonando por TCP o desde un fichero y un horario de programas; además envía grupos de formato libre y anuncia aplicaciones de datos abiertos (docs/LIVE.md). Probado solo con pruebas en un PC; nada de esto transmite. También tiene mensajes de tráfico (TMC) y avisos de emergencia (EWS), ambos apagados de fábrica y sin probar con ningún receptor (docs/TMC_EWS.md).',
        ' Drei Eingänge können ändern, was gesendet wird, alle aus, bis die Einstellungen sie einschalten: ein Teil von UECP über TCP, Zeilen zum laufenden Titel über TCP oder aus einer Datei und ein Programmzeitplan; außerdem sendet die Engine Gruppen im freien Format und kündigt offene Datenanwendungen an (docs/LIVE.md). Nur mit Tests am PC erprobt; nichts davon sendet. Außerdem gibt es Verkehrsmeldungen (TMC) und Notfallwarnungen (EWS), beide ab Werk ausgeschaltet und mit keinem Empfänger erprobt (docs/TMC_EWS.md).',
        " Trois entrées peuvent changer ce qui passe à l'antenne, toutes désactivées tant que les réglages ne les activent pas : une partie d'UECP sur TCP, des lignes du titre en cours sur TCP ou depuis un fichier et une grille des programmes ; le moteur envoie aussi des groupes au format libre et annonce des applications de données ouvertes (docs/LIVE.md). Essayé uniquement avec des tests sur PC ; rien ici n'émet. Il a aussi les messages routiers (TMC) et les alertes d’urgence (EWS), tous deux désactivés d’origine et essayés avec aucun récepteur (docs/TMC_EWS.md).",
        " Tre ingressi possono cambiare ciò che va in onda, tutti spenti finché le impostazioni non li accendono: una parte di UECP su TCP, righe del brano in corso su TCP o da un file e un orario dei programmi; invia inoltre gruppi a formato libero e annuncia applicazioni di dati aperti (docs/LIVE.md). Provato solo con test su PC; nulla qui trasmette. Ha anche i messaggi sul traffico (TMC) e gli avvisi di emergenza (EWS), entrambi spenti di fabbrica e non provati con alcun ricevitore (docs/TMC_EWS.md).",
        '放送内容を変える入力が 3 つあり、設定で有効にするまではすべてオフです。TCP 経由の UECP の一部、TCP またはファイルから読む「放送中の曲」の行、番組タイムテーブルです。自由形式グループの送信とオープンデータアプリケーションの告知もできます（docs/LIVE.md）。PC 上のテストでのみ確認しており、送信はしません。交通情報（TMC）と緊急警報（EWS）にも対応します。どちらも出荷時はオフで、受信機での確認はしていません（docs/TMC_EWS.md）。',
        '有三种输入可以改变播出内容，在设置开启前全部关闭：基于 TCP 的部分 UECP、通过 TCP 或文件读取的“正在播放”文本行，以及节目时间表；引擎还能发送自由格式组并通告开放数据应用（docs/LIVE.md）。仅在 PC 上测试过；这里不进行任何发射。它还提供交通信息（TMC）和紧急警报（EWS），两者出厂时均为关闭，且未用任何接收机试过（docs/TMC_EWS.md）。',
        ' Três entradas podem mudar o que vai para o ar, todas desligadas até as definições as ligarem: uma parte do UECP por TCP, linhas do que está a tocar por TCP ou a partir de um ficheiro e um horário de programas; envia também grupos de formato livre e anuncia aplicações de dados abertos (docs/LIVE.md). Experimentado apenas com testes num PC; nada disto transmite. Tem também mensagens de trânsito (TMC) e avisos de emergência (EWS), ambos desligados de fábrica e não experimentados com nenhum recetor (docs/TMC_EWS.md).',
    ],
    "NODE-RDS": [
        ' The node also holds the UECP, now playing and timetable inputs, off by default, and its web panel says which are on; the subcarrier is still not generated on the chip. Tried over the loopback of a PC, not on a board.',
        ' El nodo tiene además las entradas UECP, de lo que está sonando y del horario, apagadas por defecto, y su panel web dice cuáles están encendidas; la subportadora sigue sin generarse en el chip. Probado en bucle local en un PC, no en una placa.',
        ' Der Knoten hat außerdem die Eingänge für UECP, laufenden Titel und Zeitplan, ab Werk aus, und sein Webpanel zeigt, welche eingeschaltet sind; der Unterträger wird weiterhin nicht auf dem Chip erzeugt. Über die Loopback-Schnittstelle eines PC erprobt, nicht auf einer Platine.',
        " Le nœud a aussi les entrées UECP, titre en cours et grille horaire, désactivées par défaut, et son panneau web indique lesquelles sont actives ; la sous-porteuse n'est toujours pas générée sur la puce. Essayé en boucle locale sur un PC, pas sur une carte.",
        ' Il nodo ha anche gli ingressi UECP, brano in corso e orario, spenti per impostazione predefinita, e il suo pannello web indica quali sono accesi; la sottoportante non è ancora generata sul chip. Provato in loopback su un PC, non su una scheda.',
        'ノードには UECP、放送中の曲、タイムテーブルの入力もあり（既定で無効）、Web パネルにはどれが有効かが表示されます。副搬送波はまだチップ上で生成しません。PC のループバックで確認しており、基板では試していません。',
        '节点还具备 UECP、正在播放和时间表输入（默认关闭），网页面板显示哪些已开启；芯片上仍不生成副载波。仅通过 PC 本地回环测试过，未在电路板上试过。',
        ' O nó tem também as entradas UECP, do que está a tocar e do horário, desligadas por predefinição, e o seu painel web diz quais estão ligadas; a subportadora continua a não ser gerada no chip. Experimentado em loopback num PC, não numa placa.',
    ],
}
for key, text in _ON_AIR.items():
    EXTRA_TODAY[key] = [f"{old}{new}" for old, new in zip(EXTRA_TODAY[key], text)]

# The state of the server and of Studio, which have more than the other partial repositories.
SERVICE_HONESTY = [
    '**Where it stands:** version 0.0.1. So far there are the first pieces of the audio chain, optional accounts and updates that are off by default, tried only with automated tests and in simulation; the rest of the features below are planned. Nothing has been tried on real hardware.',
    '**Dónde está:** versión 0.0.1. Por ahora hay las primeras piezas de la cadena de audio, cuentas opcionales y actualizaciones apagadas por defecto, probadas solo con pruebas automáticas y en simulación; el resto de las funciones de abajo está previsto. Nada se ha probado en hardware real.',
    '**Stand:** Version 0.0.1. Bisher gibt es die ersten Teile der Audiokette, optionale Konten und standardmäßig ausgeschaltete Aktualisierungen, nur mit automatischen Tests und in der Simulation erprobt; die übrigen unten genannten Funktionen sind geplant. Auf echter Hardware wurde nichts erprobt.',
    "**Où en est le projet :** version 0.0.1. Au-delà du squelette, il y a les premiers éléments de la chaîne audio, des comptes facultatifs et des mises à jour désactivées par défaut, essayés seulement avec des tests automatiques et en simulation ; les autres fonctions ci-dessous sont prévues. Rien n'a été essayé sur du matériel réel.",
    '**A che punto è:** versione 0.0.1. Finora ci sono i primi pezzi della catena audio, account facoltativi e aggiornamenti disattivati per impostazione predefinita, provati solo con test automatici e in simulazione; le altre funzioni qui sotto sono previste. Nulla è stato provato su hardware reale.',
    '**現状:** バージョン 0.0.1。現時点では、オーディオチェーンの最初の部分、任意のアカウント、既定で無効の更新機能があります。自動テストとシミュレーションでのみ確認しています。以下のその他の機能は計画段階です。実機では何も試していません。',
    '**现状：** 版本 0.0.1。目前已有音频链的首批部分、可选账户和默认关闭的更新功能，仅经过自动化测试和仿真验证；下列其余功能为计划内容。尚未在真实硬件上进行任何测试。',
    '**Ponto da situação:** versão 0.0.1. Por agora há as primeiras peças da cadeia de áudio, contas opcionais e atualizações desligadas por predefinição, experimentadas apenas com testes automáticos e em simulação; as restantes funções abaixo estão previstas. Nada foi experimentado em hardware real.',
]
_SERVICE_SOFTWARE = [
    'Partly written: the audio chain status, alarms, the read token, accounts and updates are written and tried only with tests and in simulation; other planned features are not written.',
    'Escrito en parte: el estado de la cadena de audio, las alarmas, el token de lectura, las cuentas y las actualizaciones están escritos y probados solo con pruebas y en simulación; otras funciones previstas no están escritas.',
    'Teilweise geschrieben: Zustand der Audiokette, Alarme, Lese-Token, Konten und Aktualisierungen sind geschrieben und nur mit Tests und in der Simulation erprobt; andere geplante Funktionen fehlen.',
    "Écrit en partie : l'état de la chaîne audio, les alarmes, le jeton de lecture, les comptes et les mises à jour sont écrits et essayés seulement avec des tests et en simulation ; d'autres fonctions prévues ne sont pas écrites.",
    'Scritto in parte: lo stato della catena audio, gli allarmi, il token di lettura, gli account e gli aggiornamenti sono scritti e provati solo con test e in simulazione; altre funzioni previste non sono scritte.',
    '一部実装済み。オーディオチェーンの状態、アラーム、読み取りトークン、アカウント、更新は実装済みで、テストとシミュレーションでのみ確認しています。その他の予定機能は未実装です。',
    '部分已编写：音频链状态、告警、读取令牌、账户和更新功能已编写，仅经过测试和仿真验证；其他计划功能尚未编写。',
    'Escrito em parte: o estado da cadeia de áudio, os alarmes, o token de leitura, as contas e as atualizações estão escritos e experimentados apenas com testes e em simulação; outras funções previstas não estão escritas.',
]


def service_status_rows(rows):
    """The partial state rows with the software row of the server and Studio."""
    partial = partial_status_rows(rows)
    light, areas, _ = partial[0]
    return [(light, areas, _SERVICE_SOFTWARE), *partial[1:]]

# Pairing and discovery, the web panel of the nodes, RDS traffic messages and emergency warnings.
_NEWER = {
    "API": [
        " The server contract also declares pairing a phone by QR and the switches of pairing and of discovery on the local network (both off from the factory), and the traffic messages (TMC) and emergency warnings (EWS) of RDS: their switches, off from the factory, the role and confirmation an alarm or a test needs, its time limit, a route to end it and the warnings in the emission log.",
        " El contrato del servidor declara además el emparejado de un teléfono por QR y los interruptores del emparejado y del descubrimiento en la red local (ambos apagados de fábrica), y los mensajes de tráfico (TMC) y avisos de emergencia (EWS) del RDS: sus interruptores, apagados de fábrica, el rol y la confirmación que exige una alarma o una prueba, su tiempo máximo, una ruta para terminarla y los avisos en el registro de emisión.",
        " Der Serververtrag beschreibt außerdem das Koppeln eines Telefons per QR-Code und die Schalter für Kopplung und Suche im lokalen Netzwerk (beide ab Werk ausgeschaltet) sowie die Verkehrsmeldungen (TMC) und Notfallwarnungen (EWS) des RDS: ihre ab Werk ausgeschalteten Schalter, die für einen Alarm oder Test nötige Rolle und Bestätigung, seine Höchstdauer, eine Route zum Beenden und die Warnungen im Sendeprotokoll.",
        " Le contrat du serveur décrit aussi l'appairage d'un téléphone par QR code et les interrupteurs de l'appairage et de la découverte sur le réseau local (désactivés d'usine), ainsi que les messages de trafic (TMC) et les alertes d'urgence (EWS) du RDS : leurs interrupteurs, désactivés d'usine, le rôle et la confirmation qu'exige une alarme ou un test, sa durée maximale, une route pour y mettre fin et les alertes dans le journal d'émission.",
        " Il contratto del server descrive anche l'abbinamento di un telefono tramite QR e gli interruttori dell'abbinamento e del rilevamento sulla rete locale (disattivati di fabbrica), oltre ai messaggi sul traffico (TMC) e agli avvisi di emergenza (EWS) dell'RDS: i loro interruttori, disattivati di fabbrica, il ruolo e la conferma richiesti per un allarme o una prova, la durata massima, una rotta per terminarlo e gli avvisi nel registro di emissione.",
        "サーバー契約は、QRコードによる電話のペアリングと、ペアリングおよびローカルネットワーク上の検出のスイッチ（どちらも出荷時オフ）も定義します。さらにRDSの交通情報（TMC）と緊急警報（EWS）、すなわち出荷時オフのスイッチ、警報や試験に必要な権限と確認、最長時間、終了させるルート、放送ログの警報記録も定義します。",
        "服务器契约还定义了通过二维码配对手机，以及配对和局域网发现的开关（出厂均关闭）；还定义了 RDS 的交通信息（TMC）和紧急警报（EWS）：出厂关闭的开关、发布警报或测试所需的角色与确认、最长时间、结束警报的路由，以及播出日志中的警报记录。",
        " O contrato do servidor declara também o emparelhamento de um telemóvel por QR e os interruptores do emparelhamento e da descoberta na rede local (ambos desligados de fábrica), e as mensagens de trânsito (TMC) e avisos de emergência (EWS) do RDS: os seus interruptores, desligados de fábrica, a função e a confirmação que um alarme ou um teste exigem, o tempo máximo, uma rota para o terminar e os avisos no registo de emissão.",
    ],
    "SERVER": [
        " It can pair a phone by QR (a code of one use and five minutes, made by an administrator, with no password or token in it) and answer the apps that look for it on the local network (UDP 18545, local addresses only), both off from the factory; on an installation made before the server unit received the certificate, run deploy/install.sh once more so that the QR carries its fingerprint. It also records the silences a real node reports. It has the traffic messages (TMC) and emergency warnings (EWS) of RDS, off from the factory: an alarm or a test needs an administrator or a technician and a confirmation, is written to the emission log and ends after 30 minutes unless the settings say otherwise. Tried with automated tests and a simulated node only, not with a phone or a receiver.",
        " Puede emparejar un teléfono por QR (un código de un solo uso y cinco minutos, creado por un administrador, sin contraseña ni token) y responder a las apps que lo buscan en la red local (UDP 18545, solo direcciones locales), ambos apagados de fábrica; en una instalación hecha antes de que la unidad del servidor recibiera el certificado, hay que ejecutar otra vez deploy/install.sh para que el QR lleve su huella. Registra además los silencios que informa un nodo real. Tiene los mensajes de tráfico (TMC) y avisos de emergencia (EWS) del RDS, apagados de fábrica: una alarma o una prueba exige un administrador o un técnico y una confirmación, queda en el registro de emisión y termina a los 30 minutos salvo que los ajustes digan otra cosa. Probado solo con pruebas automáticas y un nodo simulado, no con un teléfono ni un receptor.",
        " Er kann ein Telefon per QR-Code koppeln (ein von einem Administrator erzeugter Einmalcode, fünf Minuten gültig, ohne Kennwort oder Token) und Apps antworten, die ihn im lokalen Netzwerk suchen (UDP 18545, nur lokale Adressen), beides ab Werk ausgeschaltet; bei einer Installation, die vor der Übergabe des Zertifikats an die Server-Unit erfolgte, muss deploy/install.sh erneut ausgeführt werden, damit der QR-Code den Fingerabdruck enthält. Außerdem protokolliert er die Stille, die ein echter Knoten meldet. Er bietet die Verkehrsmeldungen (TMC) und Notfallwarnungen (EWS) des RDS, ab Werk ausgeschaltet: Ein Alarm oder Test braucht einen Administrator oder Techniker und eine Bestätigung, steht im Sendeprotokoll und endet nach 30 Minuten, wenn die Einstellungen nichts anderes sagen. Nur mit automatischen Tests und einem simulierten Knoten erprobt, nicht mit einem Telefon oder Empfänger.",
        " Il peut appairer un téléphone par QR code (un code à usage unique valable cinq minutes, créé par un administrateur, sans mot de passe ni jeton) et répondre aux applications qui le cherchent sur le réseau local (UDP 18545, adresses locales uniquement), les deux désactivés d'usine ; sur une installation faite avant que l'unité du serveur ne reçoive le certificat, il faut relancer deploy/install.sh pour que le QR porte son empreinte. Il enregistre aussi les silences signalés par un nœud réel. Il propose les messages de trafic (TMC) et les alertes d'urgence (EWS) du RDS, désactivés d'usine : une alarme ou un test exige un administrateur ou un technicien et une confirmation, est inscrit au journal d'émission et se termine au bout de 30 minutes sauf réglage contraire. Essayé uniquement avec des tests automatiques et un nœud simulé, ni avec un téléphone ni avec un récepteur.",
        " Può abbinare un telefono tramite QR (un codice monouso valido cinque minuti, creato da un amministratore, senza password né token) e rispondere alle app che lo cercano sulla rete locale (UDP 18545, solo indirizzi locali), entrambi disattivati di fabbrica; su un'installazione fatta prima che l'unità del server ricevesse il certificato occorre eseguire di nuovo deploy/install.sh perché il QR ne contenga l'impronta. Registra inoltre i silenzi segnalati da un nodo reale. Ha i messaggi sul traffico (TMC) e gli avvisi di emergenza (EWS) dell'RDS, disattivati di fabbrica: un allarme o una prova richiede un amministratore o un tecnico e una conferma, è scritto nel registro di emissione e termina dopo 30 minuti salvo diversa impostazione. Provato solo con test automatici e un nodo simulato, non con un telefono né un ricevitore.",
        "QRコードで電話をペアリングでき（管理者が発行する一回限り・有効5分のコードで、パスワードやトークンは含みません）、ローカルネットワークで検索するアプリに応答できます（UDP 18545、ローカルアドレスのみ）。どちらも出荷時はオフです。サーバーのユニットが証明書を受け取るようになる前に導入した環境では、QRコードに指紋が入るように deploy/install.sh をもう一度実行してください。実際のノードが報告する無音も記録します。RDSの交通情報（TMC）と緊急警報（EWS）も出荷時オフで備えています。警報や試験には管理者か技術者の権限と確認が必要で、放送ログに記録され、設定で変えない限り30分で終了します。自動テストと模擬ノードでのみ確認し、電話や受信機では確認していません。",
        "可以通过二维码配对手机（由管理员生成的一次性代码，五分钟有效，不含密码或令牌），并回应在局域网中查找它的应用（UDP 18545，仅限本地地址），两者出厂均关闭；如果安装早于服务器单元获得证书，需要再运行一次 deploy/install.sh，二维码才会带有证书指纹。它还记录真实节点报告的静音。它提供 RDS 的交通信息（TMC）和紧急警报（EWS），出厂关闭：发布警报或测试需要管理员或技术员并经确认，会写入播出日志，除非设置另有规定，30 分钟后结束。仅用自动化测试和模拟节点试过，未用手机或接收机试过。",
        " Pode emparelhar um telemóvel por QR (um código de uma única utilização e cinco minutos, criado por um administrador, sem palavra-passe nem token) e responder às aplicações que o procuram na rede local (UDP 18545, apenas endereços locais), ambos desligados de fábrica; numa instalação feita antes de a unidade do servidor receber o certificado, é preciso executar novamente deploy/install.sh para que o QR leve a sua impressão digital. Regista ainda os silêncios que um nó real comunica. Tem as mensagens de trânsito (TMC) e avisos de emergência (EWS) do RDS, desligados de fábrica: um alarme ou um teste exige um administrador ou um técnico e uma confirmação, fica no registo de emissão e termina ao fim de 30 minutos salvo indicação em contrário nas definições. Experimentado apenas com testes automáticos e um nó simulado, não com um telemóvel nem um recetor.",
    ],
    "STUDIO": [
        " Its System area pairs a phone by QR and switches the discovery of the server on the local network, both off from the factory and changed by an administrator. The Transmitter area also warns when a power was limited to the maximum of the node, and no longer shows the power as held for a node whose report is old. Automated tests only; not tried with a phone.",
        " Su área de Sistema empareja un teléfono por QR y activa el descubrimiento del servidor en la red local, ambos apagados de fábrica y cambiados por un administrador. El área Transmisor avisa además cuando una potencia se ha limitado al máximo del nodo, y ya no muestra la potencia como retenida en un nodo cuyo informe es antiguo. Solo pruebas automáticas; no probado con un teléfono.",
        " Der Bereich System koppelt ein Telefon per QR-Code und schaltet die Suche nach dem Server im lokalen Netzwerk, beides ab Werk ausgeschaltet und von einem Administrator zu ändern. Der Bereich Sender warnt außerdem, wenn eine Leistung auf das Maximum des Knotens begrenzt wurde, und zeigt bei einem Knoten mit veraltetem Bericht die Leistung nicht mehr als zurückgehalten an. Nur automatische Tests; nicht mit einem Telefon erprobt.",
        " Sa zone Système appaire un téléphone par QR code et active la découverte du serveur sur le réseau local, les deux désactivés d'usine et modifiés par un administrateur. La zone Émetteur avertit aussi lorsqu'une puissance a été limitée au maximum du nœud, et n'affiche plus la puissance comme retenue pour un nœud dont le rapport est ancien. Tests automatiques seulement ; non essayé avec un téléphone.",
        " La sua area Sistema abbina un telefono tramite QR e attiva il rilevamento del server sulla rete locale, entrambi disattivati di fabbrica e modificati da un amministratore. L'area Trasmettitore avvisa inoltre quando una potenza è stata limitata al massimo del nodo, e non mostra più la potenza come trattenuta per un nodo il cui rapporto è vecchio. Solo test automatici; non provato con un telefono.",
        "システム領域では、QRコードで電話をペアリングし、ローカルネットワークでのサーバー検出を切り替えます。どちらも出荷時はオフで、管理者が変更します。送信機領域は、出力がノードの上限に制限されたときに警告し、報告が古いノードでは出力を保持中と表示しなくなりました。自動テストのみで、電話では確認していません。",
        "其“系统”区域可通过二维码配对手机，并开关局域网中的服务器发现功能，两者出厂均关闭，由管理员更改。“发射机”区域在功率被限制到节点最大值时给出提示，对报告已过时的节点不再显示功率被保持。仅有自动化测试，未用手机试过。",
        " A sua área Sistema emparelha um telemóvel por QR e liga a descoberta do servidor na rede local, ambos desligados de fábrica e alterados por um administrador. A área Transmissor avisa também quando uma potência foi limitada ao máximo do nó, e deixa de mostrar a potência como retida num nó cujo relatório é antigo. Apenas testes automáticos; não experimentado com um telemóvel.",
    ],
    "ANDROID": [
        " The server can also be set up by scanning the pairing QR code of Studio or by searching the local network, each with its switch, off as delivered; neither signs anybody in. The emission page shows the silences the nodes report. Unit tests only; not tried on a phone.",
        " El servidor también se puede configurar escaneando el QR de emparejado de Studio o buscando en la red local, cada cosa con su interruptor, apagado de fábrica; ninguna inicia sesión. La página de emisión muestra los silencios que informan los nodos. Solo pruebas unitarias; no probado en un teléfono.",
        " Der Server lässt sich auch durch Scannen des Kopplungs-QR-Codes von Studio oder durch Suche im lokalen Netzwerk einrichten, jeweils mit eigenem, ab Werk ausgeschaltetem Schalter; keines davon meldet jemanden an. Die Sendeseite zeigt die Stille, die die Knoten melden. Nur Unit-Tests; nicht auf einem Telefon erprobt.",
        " Le serveur peut aussi être configuré en scannant le QR code d'appairage de Studio ou en cherchant sur le réseau local, chacun avec son interrupteur, désactivé à la livraison ; aucun n'ouvre de session. La page d'émission montre les silences signalés par les nœuds. Tests unitaires seulement ; non essayé sur un téléphone.",
        " Il server si può configurare anche scansionando il QR di abbinamento di Studio o cercando sulla rete locale, ciascuno con il suo interruttore, disattivato di fabbrica; nessuno dei due effettua l'accesso. La pagina di emissione mostra i silenzi segnalati dai nodi. Solo test unitari; non provato su un telefono.",
        "サーバーは、StudioのペアリングQRコードの読み取りやローカルネットワークの検索でも設定できます。それぞれにスイッチがあり、出荷時はオフで、どちらもサインインは行いません。放送ページにはノードが報告する無音が表示されます。単体テストのみで、電話では確認していません。",
        "还可以通过扫描 Studio 的配对二维码或搜索局域网来设置服务器，两种方式各有开关，出厂关闭；两者都不会替任何人登录。播出页面显示节点报告的静音。仅有单元测试，未在手机上试过。",
        " O servidor também pode ser configurado lendo o QR de emparelhamento do Studio ou procurando na rede local, cada um com o seu interruptor, desligado de fábrica; nenhum inicia sessão. A página de emissão mostra os silêncios que os nós comunicam. Apenas testes unitários; não experimentado num telemóvel.",
    ],
    "SDK": [
        " Both clients also cover the traffic messages and emergency warnings of RDS (switches, confirmation, ending a warning, the warnings of the emission log) and the routes of pairing and discovery; no receiver has been tried.",
        " Los dos clientes cubren además los mensajes de tráfico y avisos de emergencia del RDS (interruptores, confirmación, terminar un aviso, los avisos del registro de emisión) y las rutas de emparejado y descubrimiento; no se ha probado ningún receptor.",
        " Beide Clients decken außerdem die Verkehrsmeldungen und Notfallwarnungen des RDS ab (Schalter, Bestätigung, Beenden einer Warnung, die Warnungen im Sendeprotokoll) sowie die Routen für Kopplung und Suche; mit keinem Empfänger erprobt.",
        " Les deux clients couvrent aussi les messages de trafic et les alertes d'urgence du RDS (interrupteurs, confirmation, fin d'une alerte, les alertes du journal d'émission) et les routes d'appairage et de découverte ; aucun récepteur n'a été essayé.",
        " Entrambi i client coprono anche i messaggi sul traffico e gli avvisi di emergenza dell'RDS (interruttori, conferma, termine di un avviso, gli avvisi del registro di emissione) e le rotte di abbinamento e rilevamento; nessun ricevitore è stato provato.",
        "どちらのクライアントも、RDSの交通情報と緊急警報（スイッチ、確認、警報の終了、放送ログの警報）およびペアリングと検出のルートにも対応します。受信機では確認していません。",
        "两个客户端还支持 RDS 的交通信息和紧急警报（开关、确认、结束警报、播出日志中的警报）以及配对与发现的路由；未用任何接收机试过。",
        " Os dois clientes cobrem também as mensagens de trânsito e avisos de emergência do RDS (interruptores, confirmação, terminar um aviso, os avisos do registo de emissão) e as rotas de emparelhamento e descoberta; nenhum recetor foi experimentado.",
    ],
    "FIRMWARE": [
        " That web panel groups the settings by area, with names in eight languages and a list for everything that is on or off; a node can offer functions of its own that a signed-in session switches, and one that puts a warning on air is switched only after a confirmation. It also keeps the settings of a power timetable for a transmitter node, off as delivered. Tried on a PC, not on a board.",
        " Ese panel web agrupa los ajustes por áreas, con nombres en ocho idiomas y una lista para todo lo que se activa o desactiva; un nodo puede ofrecer funciones propias que activa una sesión iniciada, y la que pone un aviso en antena solo se activa tras una confirmación. También guarda los ajustes de un horario de potencia para un nodo de transmisor, apagado de fábrica. Probado en un PC, no en una placa.",
        " Dieses Web-Panel gruppiert die Einstellungen nach Bereichen, mit Namen in acht Sprachen und einer Auswahlliste für alles, was ein- oder ausgeschaltet wird; ein Knoten kann eigene Funktionen anbieten, die eine angemeldete Sitzung schaltet, und eine, die eine Warnung auf Sendung bringt, wird erst nach einer Bestätigung geschaltet. Außerdem speichert es die Einstellungen eines Leistungszeitplans für einen Senderknoten, ab Werk ausgeschaltet. Am PC erprobt, nicht auf einer Platine.",
        " Ce panneau web regroupe les réglages par domaine, avec des noms en huit langues et une liste pour tout ce qui s'active ou se désactive ; un nœud peut proposer des fonctions propres qu'une session ouverte active, et celle qui met une alerte à l'antenne ne s'active qu'après une confirmation. Il garde aussi les réglages d'un programme horaire de puissance pour un nœud d'émetteur, désactivé à la livraison. Essayé sur un PC, pas sur une carte.",
        " Quel pannello web raggruppa le impostazioni per aree, con nomi in otto lingue e un elenco per tutto ciò che si attiva o disattiva; un nodo può offrire funzioni proprie che una sessione autenticata attiva, e quella che manda in onda un avviso si attiva solo dopo una conferma. Conserva inoltre le impostazioni di un orario di potenza per un nodo di trasmettitore, disattivato di fabbrica. Provato su un PC, non su una scheda.",
        "このWebパネルは設定を分野ごとにまとめ、項目名は8言語で、オン・オフする項目はすべて一覧から選びます。ノードはサインインしたセッションで切り替える独自の機能を提供でき、警報を放送に出す機能は確認の後にだけ切り替わります。送信機ノード向けの出力タイムテーブルの設定も保持し、出荷時はオフです。PCで確認し、基板では未確認です。",
        "该网页面板按区域归类设置，名称提供八种语言，所有开关项都从列表中选择；节点可以提供由已登录会话开关的自有功能，其中向空中发出警报的功能只有在确认后才会切换。它还保存发射机节点的功率时间表设置，出厂关闭。仅在 PC 上试过，未在电路板上试过。",
        " Esse painel web agrupa as definições por áreas, com nomes em oito línguas e uma lista para tudo o que se liga ou desliga; um nó pode oferecer funções próprias que uma sessão iniciada liga, e a que põe um aviso no ar só é ligada após uma confirmação. Guarda ainda as definições de um horário de potência para um nó de transmissor, desligado de fábrica. Experimentado num PC, não numa placa.",
    ],
    "NODE-RDS": [
        " The node's web panel groups the settings by area (node and network, panel and updates and, where the node has them, network audio and transmitter power), with names in eight languages and a list for everything that is on or off; tried on a PC, not on a board. The panel also switches the timetable, the now playing and UECP inputs, the traffic flags, the clock time and the rotation of the station name, and edits the name and the RadioText. Its RDS settings also take traffic messages (TMC) and emergency warnings (EWS), both off as delivered; the web panel switches them and starts or ends a warning only after a confirmation, and a restart never brings a warning back. Tried on a PC only, with no receiver.",
        " El panel web del nodo agrupa los ajustes por áreas (nodo y red, panel y actualizaciones y, donde el nodo los tiene, audio en la red y potencia del transmisor), con nombres en ocho idiomas y una lista para todo lo que se activa o desactiva; probado en un PC, no en una placa. El panel activa además el horario, las entradas de tema en emisión y UECP, las marcas de tráfico, la hora y la rotación del nombre de la emisora, y edita el nombre y el RadioText. Sus ajustes RDS admiten además mensajes de tráfico (TMC) y avisos de emergencia (EWS), ambos apagados de fábrica; el panel web los activa y solo inicia o termina un aviso tras una confirmación, y un reinicio nunca recupera un aviso. Probado solo en un PC, sin receptor.",
        " Das Web-Panel des Knotens gruppiert die Einstellungen nach Bereichen (Knoten und Netzwerk, Panel und Updates sowie, wo der Knoten sie hat, Audio im Netzwerk und Senderleistung), mit Namen in acht Sprachen und einer Auswahlliste für alles, was ein- oder ausgeschaltet wird; am PC erprobt, nicht auf einer Platine. Das Panel schaltet außerdem den Zeitplan, die Eingänge für den laufenden Titel und UECP, die Verkehrskennungen, die Uhrzeit und den Wechsel des Sendernamens und bearbeitet Name und RadioText. Seine RDS-Einstellungen nehmen außerdem Verkehrsmeldungen (TMC) und Notfallwarnungen (EWS) an, beide ab Werk ausgeschaltet; das Web-Panel schaltet sie ein und startet oder beendet eine Warnung erst nach einer Bestätigung, und ein Neustart stellt nie eine Warnung wieder her. Nur am PC erprobt, ohne Empfänger.",
        " Le panneau web du nœud regroupe les réglages par domaine (nœud et réseau, panneau et mises à jour et, lorsque le nœud les a, audio sur le réseau et puissance de l'émetteur), avec des noms en huit langues et une liste pour tout ce qui s'active ou se désactive ; essayé sur un PC, pas sur une carte. Le panneau active aussi le programme horaire, les entrées du titre en cours et UECP, les indicateurs de trafic, l'heure et la rotation du nom de la station, et modifie le nom et le RadioText. Ses réglages RDS acceptent aussi les messages de trafic (TMC) et les alertes d'urgence (EWS), tous deux désactivés à la livraison ; le panneau web les active et ne lance ou ne termine une alerte qu'après une confirmation, et un redémarrage ne rétablit jamais une alerte. Essayé uniquement sur un PC, sans récepteur.",
        " Il pannello web del nodo raggruppa le impostazioni per aree (nodo e rete, pannello e aggiornamenti e, dove il nodo le ha, audio in rete e potenza del trasmettitore), con nomi in otto lingue e un elenco per tutto ciò che si attiva o disattiva; provato su un PC, non su una scheda. Il pannello attiva anche l'orario, gli ingressi del brano in onda e UECP, gli indicatori di traffico, l'ora e la rotazione del nome dell'emittente, e modifica il nome e il RadioText. Le sue impostazioni RDS accettano anche i messaggi sul traffico (TMC) e gli avvisi di emergenza (EWS), entrambi disattivati di fabbrica; il pannello web li attiva e avvia o termina un avviso solo dopo una conferma, e un riavvio non ripristina mai un avviso. Provato solo su un PC, senza ricevitore.",
        "ノードのWebパネルは、設定を分野ごと（ノードとネットワーク、パネルと更新、ノードにある場合はネットワーク音声と送信機の出力）にまとめ、項目名は8言語で、オン・オフする項目はすべて一覧から選びます。PCで確認したもので、基板では未確認です。パネルではタイムテーブル、再生中の曲とUECPの入力、交通フラグ、時刻、局名の切り替え表示もオン・オフでき、局名とRadioTextを編集できます。RDS設定は交通情報（TMC）と緊急警報（EWS）にも対応し、どちらも出荷時はオフです。Webパネルで切り替え、警報の開始と終了は確認の後にだけ行われ、再起動で警報が復活することはありません。PCでのみ確認し、受信機では確認していません。",
        "节点的网页面板按区域归类设置（节点与网络、面板与更新，以及节点具备时的网络音频和发射机功率），名称提供八种语言，所有开关项都从列表中选择；仅在 PC 上试过，未在电路板上试过。面板还可开关时间表、正在播放与 UECP 输入、交通标志、时钟时间和台名轮换，并编辑台名与 RadioText。其 RDS 设置还支持交通信息（TMC）和紧急警报（EWS），两者出厂时均关闭；网页面板可开启它们，且只有在确认后才会启动或结束警报，重启绝不会恢复警报。仅在 PC 上试过，没有接收机。",
        " O painel web do nó agrupa as definições por áreas (nó e rede, painel e atualizações e, quando o nó as tem, áudio na rede e potência do transmissor), com nomes em oito línguas e uma lista para tudo o que se liga ou desliga; experimentado num PC, não numa placa. O painel liga também o horário, as entradas do tema em emissão e UECP, os indicadores de trânsito, a hora e a rotação do nome da estação, e edita o nome e o RadioText. As suas definições RDS aceitam também mensagens de trânsito (TMC) e avisos de emergência (EWS), ambos desligados de fábrica; o painel web liga-os e só inicia ou termina um aviso após uma confirmação, e um reinício nunca repõe um aviso. Experimentado apenas num PC, sem recetor.",
    ],
    "NODE-IP-MPX": [
        " The node's web panel groups the settings by area (node and network, panel and updates and, where the node has them, network audio and transmitter power), with names in eight languages and a list for everything that is on or off; tried on a PC, not on a board. Its RDS settings also take traffic messages (TMC) and emergency warnings (EWS), both off as delivered; the web panel switches them and starts or ends a warning only after a confirmation, and a restart never brings a warning back. Tried on a PC only, with no receiver.",
        " El panel web del nodo agrupa los ajustes por áreas (nodo y red, panel y actualizaciones y, donde el nodo los tiene, audio en la red y potencia del transmisor), con nombres en ocho idiomas y una lista para todo lo que se activa o desactiva; probado en un PC, no en una placa. Sus ajustes RDS admiten además mensajes de tráfico (TMC) y avisos de emergencia (EWS), ambos apagados de fábrica; el panel web los activa y solo inicia o termina un aviso tras una confirmación, y un reinicio nunca recupera un aviso. Probado solo en un PC, sin receptor.",
        " Das Web-Panel des Knotens gruppiert die Einstellungen nach Bereichen (Knoten und Netzwerk, Panel und Updates sowie, wo der Knoten sie hat, Audio im Netzwerk und Senderleistung), mit Namen in acht Sprachen und einer Auswahlliste für alles, was ein- oder ausgeschaltet wird; am PC erprobt, nicht auf einer Platine. Seine RDS-Einstellungen nehmen außerdem Verkehrsmeldungen (TMC) und Notfallwarnungen (EWS) an, beide ab Werk ausgeschaltet; das Web-Panel schaltet sie ein und startet oder beendet eine Warnung erst nach einer Bestätigung, und ein Neustart stellt nie eine Warnung wieder her. Nur am PC erprobt, ohne Empfänger.",
        " Le panneau web du nœud regroupe les réglages par domaine (nœud et réseau, panneau et mises à jour et, lorsque le nœud les a, audio sur le réseau et puissance de l'émetteur), avec des noms en huit langues et une liste pour tout ce qui s'active ou se désactive ; essayé sur un PC, pas sur une carte. Ses réglages RDS acceptent aussi les messages de trafic (TMC) et les alertes d'urgence (EWS), tous deux désactivés à la livraison ; le panneau web les active et ne lance ou ne termine une alerte qu'après une confirmation, et un redémarrage ne rétablit jamais une alerte. Essayé uniquement sur un PC, sans récepteur.",
        " Il pannello web del nodo raggruppa le impostazioni per aree (nodo e rete, pannello e aggiornamenti e, dove il nodo le ha, audio in rete e potenza del trasmettitore), con nomi in otto lingue e un elenco per tutto ciò che si attiva o disattiva; provato su un PC, non su una scheda. Le sue impostazioni RDS accettano anche i messaggi sul traffico (TMC) e gli avvisi di emergenza (EWS), entrambi disattivati di fabbrica; il pannello web li attiva e avvia o termina un avviso solo dopo una conferma, e un riavvio non ripristina mai un avviso. Provato solo su un PC, senza ricevitore.",
        "ノードのWebパネルは、設定を分野ごと（ノードとネットワーク、パネルと更新、ノードにある場合はネットワーク音声と送信機の出力）にまとめ、項目名は8言語で、オン・オフする項目はすべて一覧から選びます。PCで確認したもので、基板では未確認です。RDS設定は交通情報（TMC）と緊急警報（EWS）にも対応し、どちらも出荷時はオフです。Webパネルで切り替え、警報の開始と終了は確認の後にだけ行われ、再起動で警報が復活することはありません。PCでのみ確認し、受信機では確認していません。",
        "节点的网页面板按区域归类设置（节点与网络、面板与更新，以及节点具备时的网络音频和发射机功率），名称提供八种语言，所有开关项都从列表中选择；仅在 PC 上试过，未在电路板上试过。其 RDS 设置还支持交通信息（TMC）和紧急警报（EWS），两者出厂时均关闭；网页面板可开启它们，且只有在确认后才会启动或结束警报，重启绝不会恢复警报。仅在 PC 上试过，没有接收机。",
        " O painel web do nó agrupa as definições por áreas (nó e rede, painel e atualizações e, quando o nó as tem, áudio na rede e potência do transmissor), com nomes em oito línguas e uma lista para tudo o que se liga ou desliga; experimentado num PC, não numa placa. As suas definições RDS aceitam também mensagens de trânsito (TMC) e avisos de emergência (EWS), ambos desligados de fábrica; o painel web liga-os e só inicia ou termina um aviso após uma confirmação, e um reinício nunca repõe um aviso. Experimentado apenas num PC, sem recetor.",
    ],
    "NODE-TRANSMITTER-CONTROL": [
        " The node's web panel groups the settings by area (node and network, panel and updates and, where the node has them, network audio and transmitter power), with names in eight languages and a list for everything that is on or off; tried on a PC, not on a board. The node can follow its own power timetable, in simulation and off as delivered.",
        " El panel web del nodo agrupa los ajustes por áreas (nodo y red, panel y actualizaciones y, donde el nodo los tiene, audio en la red y potencia del transmisor), con nombres en ocho idiomas y una lista para todo lo que se activa o desactiva; probado en un PC, no en una placa. El nodo puede seguir su propio horario de potencia, en simulación y apagado de fábrica.",
        " Das Web-Panel des Knotens gruppiert die Einstellungen nach Bereichen (Knoten und Netzwerk, Panel und Updates sowie, wo der Knoten sie hat, Audio im Netzwerk und Senderleistung), mit Namen in acht Sprachen und einer Auswahlliste für alles, was ein- oder ausgeschaltet wird; am PC erprobt, nicht auf einer Platine. Der Knoten kann einem eigenen Leistungszeitplan folgen, in der Simulation und ab Werk ausgeschaltet.",
        " Le panneau web du nœud regroupe les réglages par domaine (nœud et réseau, panneau et mises à jour et, lorsque le nœud les a, audio sur le réseau et puissance de l'émetteur), avec des noms en huit langues et une liste pour tout ce qui s'active ou se désactive ; essayé sur un PC, pas sur une carte. Le nœud peut suivre son propre programme horaire de puissance, en simulation et désactivé à la livraison.",
        " Il pannello web del nodo raggruppa le impostazioni per aree (nodo e rete, pannello e aggiornamenti e, dove il nodo le ha, audio in rete e potenza del trasmettitore), con nomi in otto lingue e un elenco per tutto ciò che si attiva o disattiva; provato su un PC, non su una scheda. Il nodo può seguire un proprio orario di potenza, in simulazione e disattivato di fabbrica.",
        "ノードのWebパネルは、設定を分野ごと（ノードとネットワーク、パネルと更新、ノードにある場合はネットワーク音声と送信機の出力）にまとめ、項目名は8言語で、オン・オフする項目はすべて一覧から選びます。PCで確認したもので、基板では未確認です。ノードは独自の出力タイムテーブルに従うこともできます（シミュレーションのみ、出荷時はオフ）。",
        "节点的网页面板按区域归类设置（节点与网络、面板与更新，以及节点具备时的网络音频和发射机功率），名称提供八种语言，所有开关项都从列表中选择；仅在 PC 上试过，未在电路板上试过。节点可以按自己的功率时间表运行（仅限仿真，出厂关闭）。",
        " O painel web do nó agrupa as definições por áreas (nó e rede, painel e atualizações e, quando o nó as tem, áudio na rede e potência do transmissor), com nomes em oito línguas e uma lista para tudo o que se liga ou desliga; experimentado num PC, não numa placa. O nó pode seguir o seu próprio horário de potência, em simulação e desligado de fábrica.",
    ],
    "NODE-AUDIO-PROCESSOR": [
        " The node's web panel groups the settings by area (node and network, panel and updates and, where the node has them, network audio and transmitter power), with names in eight languages and a list for everything that is on or off; tried on a PC, not on a board.",
        " El panel web del nodo agrupa los ajustes por áreas (nodo y red, panel y actualizaciones y, donde el nodo los tiene, audio en la red y potencia del transmisor), con nombres en ocho idiomas y una lista para todo lo que se activa o desactiva; probado en un PC, no en una placa.",
        " Das Web-Panel des Knotens gruppiert die Einstellungen nach Bereichen (Knoten und Netzwerk, Panel und Updates sowie, wo der Knoten sie hat, Audio im Netzwerk und Senderleistung), mit Namen in acht Sprachen und einer Auswahlliste für alles, was ein- oder ausgeschaltet wird; am PC erprobt, nicht auf einer Platine.",
        " Le panneau web du nœud regroupe les réglages par domaine (nœud et réseau, panneau et mises à jour et, lorsque le nœud les a, audio sur le réseau et puissance de l'émetteur), avec des noms en huit langues et une liste pour tout ce qui s'active ou se désactive ; essayé sur un PC, pas sur une carte.",
        " Il pannello web del nodo raggruppa le impostazioni per aree (nodo e rete, pannello e aggiornamenti e, dove il nodo le ha, audio in rete e potenza del trasmettitore), con nomi in otto lingue e un elenco per tutto ciò che si attiva o disattiva; provato su un PC, non su una scheda.",
        "ノードのWebパネルは、設定を分野ごと（ノードとネットワーク、パネルと更新、ノードにある場合はネットワーク音声と送信機の出力）にまとめ、項目名は8言語で、オン・オフする項目はすべて一覧から選びます。PCで確認したもので、基板では未確認です。",
        "节点的网页面板按区域归类设置（节点与网络、面板与更新，以及节点具备时的网络音频和发射机功率），名称提供八种语言，所有开关项都从列表中选择；仅在 PC 上试过，未在电路板上试过。",
        " O painel web do nó agrupa as definições por áreas (nó e rede, painel e atualizações e, quando o nó as tem, áudio na rede e potência do transmissor), com nomes em oito línguas e uma lista para tudo o que se liga ou desliga; experimentado num PC, não numa placa.",
    ],
    "NODE-MONITOR": [
        " The node's web panel groups the settings by area (node and network, panel and updates and, where the node has them, network audio and transmitter power), with names in eight languages and a list for everything that is on or off; tried on a PC, not on a board.",
        " El panel web del nodo agrupa los ajustes por áreas (nodo y red, panel y actualizaciones y, donde el nodo los tiene, audio en la red y potencia del transmisor), con nombres en ocho idiomas y una lista para todo lo que se activa o desactiva; probado en un PC, no en una placa.",
        " Das Web-Panel des Knotens gruppiert die Einstellungen nach Bereichen (Knoten und Netzwerk, Panel und Updates sowie, wo der Knoten sie hat, Audio im Netzwerk und Senderleistung), mit Namen in acht Sprachen und einer Auswahlliste für alles, was ein- oder ausgeschaltet wird; am PC erprobt, nicht auf einer Platine.",
        " Le panneau web du nœud regroupe les réglages par domaine (nœud et réseau, panneau et mises à jour et, lorsque le nœud les a, audio sur le réseau et puissance de l'émetteur), avec des noms en huit langues et une liste pour tout ce qui s'active ou se désactive ; essayé sur un PC, pas sur une carte.",
        " Il pannello web del nodo raggruppa le impostazioni per aree (nodo e rete, pannello e aggiornamenti e, dove il nodo le ha, audio in rete e potenza del trasmettitore), con nomi in otto lingue e un elenco per tutto ciò che si attiva o disattiva; provato su un PC, non su una scheda.",
        "ノードのWebパネルは、設定を分野ごと（ノードとネットワーク、パネルと更新、ノードにある場合はネットワーク音声と送信機の出力）にまとめ、項目名は8言語で、オン・オフする項目はすべて一覧から選びます。PCで確認したもので、基板では未確認です。",
        "节点的网页面板按区域归类设置（节点与网络、面板与更新，以及节点具备时的网络音频和发射机功率），名称提供八种语言，所有开关项都从列表中选择；仅在 PC 上试过，未在电路板上试过。",
        " O painel web do nó agrupa as definições por áreas (nó e rede, painel e atualizações e, quando o nó as tem, áudio na rede e potência do transmissor), com nomes em oito línguas e uma lista para tudo o que se liga ou desliga; experimentado num PC, não numa placa.",
    ],
}
EXTRA_TODAY.update({key: [old + new for old, new in zip(EXTRA_TODAY.get(key, [""] * 8), more)] for key, more in _NEWER.items()})

# Traffic messages and emergency warnings in Studio.
EXTRA_TODAY["STUDIO"] = [old + new for old, new in zip(EXTRA_TODAY["STUDIO"], [
    " Its RDS editor also has, in the Complete profile, traffic messages (TMC) and emergency warnings (EWS), off by default: the server switches, a test or alarm that asks for confirmation, a notice on every area while it is on, its time limit and the warning log. Not checked against any receiver.",
    " Su editor RDS tiene además, en el perfil Completo, los mensajes de tráfico (TMC) y los avisos de emergencia (EWS), apagados de fábrica: los interruptores del servidor, una prueba o alarma que pide confirmación, un aviso en todas las áreas mientras está activo, su tiempo máximo y el registro de avisos. No comprobado con ningún receptor.",
    " Sein RDS-Editor bietet außerdem im Profil Komplett Verkehrsmeldungen (TMC) und Notfallwarnungen (EWS), ab Werk ausgeschaltet: die Schalter des Servers, einen Test oder Alarm mit Bestätigung, einen Hinweis in allen Bereichen, solange er läuft, seine Höchstdauer und das Warnprotokoll. Mit keinem Empfänger geprüft.",
    " Son éditeur RDS propose aussi, dans le profil Complet, les messages de trafic (TMC) et les alertes d'urgence (EWS), désactivés d'usine : les interrupteurs du serveur, un test ou une alarme avec confirmation, un avis dans toutes les zones tant qu'elle est active, sa durée maximale et le journal des alertes. Vérifié avec aucun récepteur.",
    " Il suo editor RDS ha inoltre, nel profilo Completo, i messaggi sul traffico (TMC) e gli avvisi di emergenza (EWS), disattivati di fabbrica: gli interruttori del server, una prova o un allarme che chiede conferma, un avviso in tutte le aree finché è attivo, la durata massima e il registro degli avvisi. Non verificato con alcun ricevitore.",
    "RDSエディターのコンプリートプロファイルには、出荷時オフの交通情報（TMC）と緊急警報（EWS）もあります。サーバーのスイッチ、確認を求める試験や警報、発信中は全領域に出る通知、最長時間、警報ログを備えます。受信機では確認していません。",
    "其 RDS 编辑器在“完整”配置档中还提供交通信息（TMC）和紧急警报（EWS），出厂关闭：服务器开关、需确认的测试或警报、生效期间在所有区域显示的提示、最长时间以及警报日志。未用任何接收机验证。",
    " O seu editor RDS tem ainda, no perfil Completo, as mensagens de trânsito (TMC) e os avisos de emergência (EWS), desligados de fábrica: os interruptores do servidor, um teste ou alarme que pede confirmação, um aviso em todas as áreas enquanto está ativo, o tempo máximo e o registo de avisos. Não verificado com nenhum recetor.",
])]

# Emergency warnings and the silence log switch in the Android app.
EXTRA_TODAY["ANDROID"] = [old + new for old, new in zip(EXTRA_TODAY["ANDROID"], [
    " While an emergency warning is on, every page shows a banner with the button to end it; a test or an alarm is started only from the RDS page, with a ticked box and a confirmation. The RDS page edits the settings of a station with the same rules as NEXUSWAVE-STUDIO, with five view profiles, station files and saved stations, live texts and the send to a node after a confirmation. RDS2 is shown as off and simulated. The emission page has the warning log, and an administrator changes the server switches of warnings and traffic messages (off by default) and the switch of the silence log. Not checked against any receiver; unit tests only.",
    " Mientras hay un aviso de emergencia activo, todas las páginas muestran una banda con el botón para terminarlo; una prueba o una alarma solo se inician desde la página RDS, con una casilla marcada y una confirmación. La página RDS edita los ajustes de una emisora con las mismas reglas que NEXUSWAVE-STUDIO, con cinco perfiles de vista, ficheros y emisoras guardadas, textos en vivo y el envío a un nodo tras una confirmación. RDS2 se muestra apagado y simulado. La página de emisión tiene el registro de avisos, y un administrador cambia los interruptores del servidor de avisos y mensajes de tráfico (apagados de fábrica) y el del registro de silencios. No comprobado con ningún receptor; solo pruebas unitarias.",
    " Solange eine Notfallwarnung läuft, zeigt jede Seite ein Banner mit der Schaltfläche zum Beenden; ein Test oder ein Alarm wird nur von der RDS-Seite aus gestartet, mit angehaktem Kästchen und Bestätigung. Die RDS-Seite bearbeitet die Einstellungen eines Senders nach denselben Regeln wie NEXUSWAVE-STUDIO, mit fünf Ansichtsprofilen, Dateien und gespeicherten Sendern, Live-Texten und dem Senden an einen Knoten nach Bestätigung. RDS2 wird als ausgeschaltet und simuliert angezeigt. Die Sendeseite enthält das Warnprotokoll, und ein Administrator ändert die Serverschalter für Warnungen und Verkehrsmeldungen (ab Werk ausgeschaltet) und den Schalter des Stille-Protokolls. Mit keinem Empfänger geprüft; nur Unit-Tests.",
    " Tant qu'une alerte d'urgence est active, chaque page affiche un bandeau avec le bouton pour y mettre fin ; un essai ou une alarme ne se lance que depuis la page RDS, avec une case cochée et une confirmation. La page RDS modifie les réglages d'une station avec les mêmes règles que NEXUSWAVE-STUDIO, avec cinq profils d'affichage, des fichiers et des stations enregistrées, des textes en direct et l'envoi à un nœud après confirmation. RDS2 est montré éteint et simulé. La page d'émission contient le journal des alertes, et un administrateur change les interrupteurs du serveur pour les alertes et les messages de trafic (désactivés d'usine) ainsi que celui du journal des silences. Vérifié avec aucun récepteur ; tests unitaires seulement.",
    " Mentre è attivo un avviso di emergenza, ogni pagina mostra una fascia con il pulsante per terminarlo; una prova o un allarme si avviano solo dalla pagina RDS, con una casella spuntata e una conferma. La pagina RDS modifica le impostazioni di una stazione con le stesse regole di NEXUSWAVE-STUDIO, con cinque profili di vista, file e stazioni salvate, testi in diretta e l'invio a un nodo dopo una conferma. RDS2 è mostrato spento e simulato. La pagina di emissione ha il registro degli avvisi, e un amministratore cambia gli interruttori del server per avvisi e messaggi sul traffico (disattivati di fabbrica) e quello del registro dei silenzi. Non verificato con alcun ricevitore; solo test unitari.",
    "緊急警報の発信中は、すべてのページに終了ボタン付きの帯が表示されます。テストや警報を開始できるのは RDS ページだけで、チェックボックスと確認が必要です。RDS ページでは NEXUSWAVE-STUDIO と同じ規則で局の設定を編集できます。表示プロファイルは5種類で、ファイルと保存した局、ライブテキスト、確認後のノードへの送信に対応します。RDS2 はオフでシミュレーションとして表示されます。放送ページには警報ログがあり、管理者は警報と交通情報のサーバースイッチ（出荷時オフ）と無音記録のスイッチを変更できます。受信機では確認しておらず、単体テストのみです。",
    "紧急警报生效期间，每个页面都会显示带结束按钮的横幅；只能在 RDS 页面发起测试或警报，需要勾选复选框并确认。RDS 页面按照与 NEXUSWAVE-STUDIO 相同的规则编辑电台设置，提供五种视图配置、文件和已保存的电台、实时文本，以及确认后向节点发送。RDS2 显示为关闭且为模拟。播出页面提供警报日志，管理员可以更改服务器的警报与交通信息开关（出厂关闭）以及静音日志开关。未用任何接收机验证，仅有单元测试。",
    " Enquanto um aviso de emergência está ativo, todas as páginas mostram uma faixa com o botão para o terminar; um teste ou um alarme só se iniciam a partir da página RDS, com uma caixa assinalada e uma confirmação. A página RDS edita as definições de uma estação com as mesmas regras do NEXUSWAVE-STUDIO, com cinco perfis de vista, ficheiros e estações guardadas, textos em direto e o envio a um nó após confirmação. O RDS2 aparece desligado e simulado. A página de emissão tem o registo de avisos, e um administrador altera os interruptores do servidor de avisos e mensagens de trânsito (desligados de fábrica) e o do registo de silêncios. Não verificado com nenhum recetor; apenas testes unitários.",
])]

# The time limit of an emergency warning and who may end it.
_LIMIT = {
    "AUDIO-DSP": [
        " An emergency alarm or test ends by itself after a configurable time (30 minutes from the factory, up to 1440; 0 sets no limit), counted in groups on air; checked with host tests only, with no receiver.",
        " Una alarma o prueba de emergencia termina sola tras un tiempo configurable (30 minutos de fábrica, hasta 1440; 0 no pone límite), contado en grupos emitidos; comprobado solo con pruebas en PC, sin receptor.",
        " Ein Notfallalarm oder Test endet von selbst nach einer einstellbaren Zeit (ab Werk 30 Minuten, höchstens 1440; 0 setzt keine Grenze), gezählt in gesendeten Gruppen; nur mit Tests am PC geprüft, ohne Empfänger.",
        " Une alarme ou un test d'urgence se termine seul après une durée réglable (30 minutes d'usine, jusqu'à 1440 ; 0 ne fixe aucune limite), comptée en groupes émis ; vérifié uniquement par des tests sur PC, sans récepteur.",
        " Un allarme o una prova di emergenza termina da sé dopo un tempo configurabile (30 minuti di fabbrica, fino a 1440; 0 non pone limiti), contato in gruppi trasmessi; verificato solo con test su PC, senza ricevitore.",
        "緊急警報や試験は、設定した時間（出荷時30分、最大1440分、0は無制限）が経つと自動的に終了します。時間は放送したグループ数で数えます。PC上のテストでのみ確認し、受信機では確認していません。",
        "紧急警报或测试在可配置的时间后自动结束（出厂 30 分钟，最长 1440 分钟，0 表示不限时），按已播出的组数计时；仅用 PC 上的测试验证，没有接收机。",
        " Um alarme ou teste de emergência termina sozinho ao fim de um tempo configurável (30 minutos de fábrica, até 1440; 0 não impõe limite), contado em grupos emitidos; verificado apenas com testes em PC, sem recetor.",
    ],
    "SERVER": [
        " Any operator may end a warning; an administrator or a technician starts one, and an operator too while the administrator has that server switch on (off from the factory); its limit is configurable from 1 to 1440 minutes, or none.",
        " Cualquier operador puede terminar un aviso; lo inicia un administrador o un técnico, y también un operador mientras el administrador tenga encendido ese interruptor del servidor (apagado de fábrica); su límite se configura de 1 a 1440 minutos, o sin límite.",
        " Jeder Operator kann eine Warnung beenden; starten kann sie ein Administrator oder Techniker, und auch ein Operator, solange der Administrator diesen Schalter des Servers eingeschaltet hat (ab Werk aus); ihre Höchstdauer ist von 1 bis 1440 Minuten einstellbar oder unbegrenzt.",
        " Tout opérateur peut mettre fin à une alerte ; un administrateur ou un technicien en lance une, et aussi un opérateur tant que l'administrateur a activé cet interrupteur du serveur (désactivé d'usine) ; sa limite se règle de 1 à 1440 minutes, ou sans limite.",
        " Qualsiasi operatore può terminare un avviso; lo avvia un amministratore o un tecnico, e anche un operatore finché l'amministratore tiene acceso quell'interruttore del server (spento di fabbrica); il limite si configura da 1 a 1440 minuti, oppure nessuno.",
        "警報の終了はどのオペレーターでもできます。開始できるのは管理者か技術者で、管理者がサーバーのスイッチ（出荷時オフ）をオンにしている間はオペレーターも開始できます。上限は1～1440分、または無制限に設定できます。",
        "任何操作员都可以结束警报；由管理员或技术员发布，当管理员开启服务器上的相应开关（出厂关闭）时，操作员也可以发布；时限可设为 1 到 1440 分钟，或不限时。",
        " Qualquer operador pode terminar um aviso; inicia-o um administrador ou um técnico, e também um operador enquanto o administrador tiver ligado esse interruptor do servidor (desligado de fábrica); o limite configura-se de 1 a 1440 minutos, ou sem limite.",
    ],
    "STUDIO": [
        " An administrator can let operators start an emergency alarm or test from the console (off from the factory). Its Updates page can also upgrade the Debian packages of the machine and send signed firmware to a node, both off until switched on and tried in simulation only.",
        " Un administrador puede permitir que los operadores inicien una alarma o prueba de emergencia desde la consola (apagado de fábrica). Su página de actualizaciones puede además actualizar los paquetes Debian de la máquina y enviar firmware firmado a un nodo, ambas cosas apagadas hasta que se activan y probadas solo en simulación.",
        " Ein Administrator kann Operatoren erlauben, einen Notfallalarm oder Test aus der Konsole zu starten (ab Werk aus). Die Seite für Aktualisierungen kann außerdem die Debian-Pakete der Maschine aktualisieren und signierte Firmware an einen Knoten senden; beides ist aus, bis man es einschaltet, und nur in der Simulation erprobt.",
        " Un administrateur peut autoriser les opérateurs à lancer une alarme ou un test d'urgence depuis la console (désactivé d'usine). Sa page des mises à jour peut aussi mettre à niveau les paquets Debian de la machine et envoyer un micrologiciel signé à un nœud, deux fonctions désactivées tant qu'on ne les active pas et essayées en simulation seulement.",
        " Un amministratore può consentire agli operatori di avviare un allarme o una prova di emergenza dalla console (spento di fabbrica). La pagina degli aggiornamenti può anche aggiornare i pacchetti Debian della macchina e inviare firmware firmato a un nodo, entrambe spente finché non si attivano e provate solo in simulazione.",
        "管理者は、オペレーターがコンソールから緊急警報や試験を開始することを許可できます（出荷時はオフ）。更新画面では、マシンの Debian パッケージの更新と、ノードへの署名済みファームウェアの送信もできます。どちらも有効にするまでオフで、シミュレーションでのみ試しています。",
        "管理员可以允许操作员从控制台发布紧急警报或测试（出厂关闭）。更新页面还可以升级本机的 Debian 软件包，并向节点发送已签名的固件；两者在开启前均关闭，且仅在仿真中试过。",
        " Um administrador pode permitir que os operadores iniciem um alarme ou teste de emergência a partir da consola (desligado de fábrica). A página de atualizações pode ainda atualizar os pacotes Debian da máquina e enviar firmware assinado a um nó, ambas desligadas até serem ligadas e experimentadas apenas em simulação.",
    ],
}
EXTRA_TODAY.update({key: [old + new for old, new in zip(EXTRA_TODAY[key], more)] for key, more in _LIMIT.items()})

# RadioText from outside sources and the additional carriers in simulation.
_SOURCES = [
    ' It can also take the RadioText from a source on the local network (an HTTP address, the metadata of a stream or a TCP server), with filters and a template, set on the serial port and off by default; and it simulates the additional carriers of RDS2 at 66.5, 71.25 and 76 kHz, with nothing on air. Tried with tests on a PC only, not on a board nor with a receiver.',
    ' También puede tomar el RadioText de una fuente de la red local (una dirección HTTP, los metadatos de una emisión o un servidor TCP), con filtros y una plantilla, que se ajusta por el puerto serie y está apagada por defecto; y simula las portadoras adicionales de RDS2 en 66,5, 71,25 y 76 kHz, sin nada en el aire. Probado solo con pruebas en un PC, ni en una placa ni con un receptor.',
    ' Er kann den RadioText auch aus einer Quelle im lokalen Netz beziehen (eine HTTP-Adresse, die Metadaten eines Streams oder ein TCP-Server), mit Filtern und einer Vorlage, eingestellt über den seriellen Anschluss und ab Werk aus; außerdem simuliert er die zusätzlichen RDS2-Träger bei 66,5, 71,25 und 76 kHz, ohne dass etwas gesendet wird. Nur mit Tests auf einem PC erprobt, weder auf einer Platine noch mit einem Empfänger.',
    " Il peut aussi prendre le RadioText d'une source du réseau local (une adresse HTTP, les métadonnées d'un flux ou un serveur TCP), avec des filtres et un modèle, réglée par le port série et désactivée par défaut ; il simule aussi les porteuses supplémentaires du RDS2 à 66,5, 71,25 et 76 kHz, sans rien à l'antenne. Essayé uniquement avec des tests sur PC, ni sur une carte ni avec un récepteur.",
    " Può anche prendere il RadioText da una sorgente della rete locale (un indirizzo HTTP, i metadati di un flusso o un server TCP), con filtri e un modello, impostata dalla porta seriale e spenta per impostazione predefinita; e simula le portanti aggiuntive dell'RDS2 a 66,5, 71,25 e 76 kHz, senza nulla in onda. Provato solo con test su PC, né su una scheda né con un ricevitore.",
    'ローカルネットワーク上のソース（HTTP アドレス、ストリームのメタデータ、TCP サーバー）から、フィルターとテンプレートを使って RadioText を取り込むこともできます。設定はシリアルポートで行い、既定では無効です。また、RDS2 の追加キャリア（66.5、71.25、76 kHz）をシミュレーションします（放送には何も出ません）。PC 上のテストでのみ確認しており、ボードや受信機では未確認です。',
    '它还可以从本地网络中的来源（HTTP 地址、流媒体元数据或 TCP 服务器）获取 RadioText，支持过滤和模板，通过串口设置，默认关闭；并仿真 RDS2 在 66.5、71.25 和 76 kHz 的附加副载波，不发射任何信号。仅在电脑上用测试验证过，未在开发板或接收机上试验。',
    ' Também pode obter o RadioText de uma fonte da rede local (um endereço HTTP, os metadados de uma emissão ou um servidor TCP), com filtros e um modelo, definida pela porta série e desligada por predefinição; e simula as portadoras adicionais do RDS2 em 66,5, 71,25 e 76 kHz, sem nada no ar. Experimentado apenas com testes num PC, nem numa placa nem com um recetor.',
]
EXTRA_TODAY["NODE-RDS"] = [f"{old}{new}" for old, new in zip(EXTRA_TODAY["NODE-RDS"], _SOURCES)]

EXTRA_TODAY['HMI-NETWORK'] = ['Early firmware and host tests, not run on a board. The module of 10.1 inches has no Ethernet of its own: the cable is prepared for a W5500 adapter on the expansion connector, which is untested and switched off as shipped. A unit with the GSL3680 touch controller needs a table of the maker that is not distributed here (see `docs/PANEL_101.md`).', 'Firmware inicial y pruebas en ordenador; no se ha ejecutado en ninguna placa. El módulo de 10,1 pulgadas no tiene Ethernet propio: el cable queda preparado para un adaptador W5500 en el conector de expansión, sin probar y apagado de fábrica. Una unidad con el controlador táctil GSL3680 necesita una tabla del fabricante que no se distribuye aquí (ver `docs/PANEL_101.md`).', 'Frühe Firmware und Tests auf dem Rechner, auf keiner Platine ausgeführt. Das 10,1-Zoll-Modul hat kein eigenes Ethernet: Das Kabel ist für einen W5500-Adapter am Erweiterungsstecker vorbereitet, ungetestet und ab Werk ausgeschaltet. Ein Gerät mit dem Touch-Controller GSL3680 braucht eine Tabelle des Herstellers, die hier nicht mitgeliefert wird (siehe `docs/PANEL_101.md`).', "Micrologiciel initial et tests sur ordinateur, jamais exécuté sur une carte. Le module de 10,1 pouces n'a pas d'Ethernet propre : le câble est préparé pour un adaptateur W5500 sur le connecteur d'extension, non testé et désactivé par défaut. Un appareil avec le contrôleur tactile GSL3680 nécessite une table du fabricant qui n'est pas distribuée ici (voir `docs/PANEL_101.md`).", "Firmware iniziale e test su computer, mai eseguito su una scheda. Il modulo da 10,1 pollici non ha Ethernet propria: il cavo è predisposto per un adattatore W5500 sul connettore di espansione, non provato e spento di fabbrica. Un'unità con il controller touch GSL3680 richiede una tabella del produttore non distribuita qui (vedi `docs/PANEL_101.md`).", '初期段階のファームウェアとホスト上のテストで、実機の基板では動かしていません。10.1 インチのモジュールには Ethernet がありません。拡張コネクターの W5500 アダプター向けにケーブル接続を用意していますが、未試験で、出荷時は無効です。GSL3680 タッチコントローラーを持つ個体には、ここでは配布しないメーカーのテーブルが必要です（`docs/PANEL_101.md` を参照）。', '早期固件与主机测试，尚未在任何电路板上运行。10.1 英寸模块本身没有以太网：有线连接为扩展接口上的 W5500 适配器预留，未经测试，出厂关闭。使用 GSL3680 触摸控制器的设备需要厂商提供的配置表，本仓库不分发（见 `docs/PANEL_101.md`）。', 'Firmware inicial e testes no computador, nunca executado numa placa. O módulo de 10,1 polegadas não tem Ethernet própria: o cabo está preparado para um adaptador W5500 no conector de expansão, não testado e desligado de fábrica. Uma unidade com o controlador tátil GSL3680 precisa de uma tabela do fabricante que não é distribuída aqui (ver `docs/PANEL_101.md`).']
