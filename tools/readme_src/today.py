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
        "It also has an audio chain view, read from the server at an interval set in a settings file (five seconds by default, never below one second), with the values the server simulates labelled as simulated; its API errors carry the HTTP status and the server code. It has not been seen in a browser.",
        "También tiene una vista de la cadena de audio, leída del servidor con un intervalo fijado en un fichero de ajustes (cinco segundos por defecto, nunca menos de uno), con los valores que simula el servidor marcados como simulados; sus errores de API llevan el estado HTTP y el código del servidor. No se ha visto en un navegador.",
        "Außerdem gibt es eine Ansicht der Audiokette, die in einem in einer Einstellungsdatei festgelegten Intervall vom Server gelesen wird (standardmäßig fünf Sekunden, nie unter einer Sekunde); vom Server simulierte Werte sind als simuliert gekennzeichnet, und die API-Fehler tragen den HTTP-Status und den Servercode. Im Browser wurde sie noch nicht gesehen.",
        "Elle propose aussi une vue de la chaîne audio, lue sur le serveur à un intervalle défini dans un fichier de réglages (cinq secondes par défaut, jamais moins d'une), avec les valeurs simulées par le serveur marquées comme simulées ; ses erreurs d'API portent l'état HTTP et le code du serveur. Elle n'a pas été vue dans un navigateur.",
        "Ha anche una vista della catena audio, letta dal server a un intervallo stabilito in un file di impostazioni (cinque secondi per impostazione predefinita, mai meno di uno), con i valori simulati dal server indicati come simulati; i suoi errori API riportano lo stato HTTP e il codice del server. Non è stata vista in un browser.",
        "設定ファイルで決めた間隔（既定は5秒、1秒未満にはなりません）でサーバーから読み込むオーディオチェーンの表示もあり、サーバーが模擬した値には「模擬」と表示されます。APIエラーにはHTTPステータスとサーバーのコードが含まれます。ブラウザーではまだ確認していません。",
        "还有音频链视图，按设置文件中设定的间隔从服务器读取（默认五秒，绝不低于一秒），服务器模拟的数值会标注为模拟；API 错误带有 HTTP 状态和服务器错误码。尚未在浏览器中查看过。",
        "Tem também uma vista da cadeia de áudio, lida do servidor com um intervalo definido num ficheiro de definições (cinco segundos por predefinição, nunca abaixo de um), com os valores simulados pelo servidor marcados como simulados; os seus erros de API trazem o estado HTTP e o código do servidor. Ainda não foi vista num navegador.",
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
        "Both clients read GET /api/v1/chain strictly, raise typed errors that carry the server code and build valid message envelopes; tried only against a stand-in server in simulation.",
        "Ambos clientes leen GET /api/v1/chain de forma estricta, lanzan errores tipados con el código del servidor y construyen envolventes de mensaje válidas; probado solo contra un servidor de pruebas en simulación.",
        "Beide Clients lesen GET /api/v1/chain streng, lösen typisierte Fehler mit dem Servercode aus und erzeugen gültige Nachrichtenumschläge; nur gegen einen Ersatzserver in der Simulation erprobt.",
        "Les deux clients lisent GET /api/v1/chain de façon stricte, lèvent des erreurs typées portant le code du serveur et construisent des enveloppes de message valides ; essayé uniquement contre un serveur de substitution en simulation.",
        "Entrambi i client leggono GET /api/v1/chain in modo rigoroso, sollevano errori tipizzati con il codice del server e costruiscono buste di messaggio valide; provato solo contro un server sostitutivo in simulazione.",
        "どちらのクライアントも GET /api/v1/chain を厳密に読み取り、サーバーのコードを含む型付きエラーを発生させ、有効なメッセージエンベロープを作成します。確認は模擬サーバーを使った試験のみです。",
        "两个客户端都会严格读取 GET /api/v1/chain，抛出带服务器错误码的类型化错误，并构造有效的消息信封；仅针对仿真中的替身服务器测试过。",
        "Ambos os clientes leem GET /api/v1/chain de forma estrita, geram erros tipados com o código do servidor e constroem envelopes de mensagem válidos; experimentado apenas contra um servidor de substituição em simulação.",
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
