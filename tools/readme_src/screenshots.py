"""NEXUSWAVE - the pictures of the running software that each README shows.

Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>. GPL-3.0-or-later.

Only pictures taken from the software itself belong here: nothing is drawn or made up. Each file lives in docs/screenshots of its
repository, next to the script that takes it again, and every caption says where the data comes from.
Entry: repository key -> list of (file name, width in percent, caption in the order of common.SUFFIXES).
"""

TITLE = ["Screenshots", "Capturas de pantalla", "Bildschirmfotos", "Captures d'écran", "Schermate", "スクリーンショット", "界面截图", "Capturas de ecrã"]

_PANEL = [
    "The static panel page opened in a browser. It is a skeleton: no data reaches it and the firmware does not serve it yet.",
    "La página estática del panel abierta en un navegador. Es un esqueleto: no le llegan datos y el firmware todavía no la sirve.",
    "Die statische Panel-Seite in einem Browser. Sie ist ein Grundgerüst: Sie erhält keine Daten und die Firmware liefert sie noch nicht aus.",
    "La page statique du panneau ouverte dans un navigateur. C'est une ébauche : aucune donnée ne lui parvient et le micrologiciel ne la sert pas encore.",
    "La pagina statica del pannello aperta in un browser. È uno scheletro: non riceve dati e il firmware non la serve ancora.",
    "ブラウザーで開いた静的なパネルページ。骨組みだけで、データは届かず、ファームウェアもまだ配信しません。",
    "在浏览器中打开的静态面板页面。它只是骨架：没有数据进入，固件也尚未提供该页面。",
    "A página estática do painel aberta num navegador. É um esqueleto: não recebe dados e o firmware ainda não a serve.",
]
_EMULATOR = [
    "The app running on an emulator, not on a real device. It is a first screen with no data.",
    "La aplicación en un emulador, no en un aparato real. Es una primera pantalla sin datos.",
    "Die App in einem Emulator, nicht auf einem echten Gerät. Ein erster Bildschirm ohne Daten.",
    "L'application dans un émulateur, pas sur un appareil réel. C'est un premier écran sans données.",
    "L'app su un emulatore, non su un dispositivo reale. È una prima schermata senza dati.",
    "実機ではなくエミュレーターで動作中のアプリ。データのない最初の画面です。",
    "在模拟器（非真实设备）上运行的应用。这是没有数据的首个界面。",
    "A aplicação num emulador, não num aparelho real. É um primeiro ecrã sem dados.",
]

SHOTS = {
    "STUDIO": [
        ("studio-dark.png", 80, [
            "Console in the dark look: node list and audio chain. Simulated data: the server's simulated chain and heartbeats from NEXUSWAVE-TEST.",
            "Consola con el aspecto oscuro: lista de nodos y cadena de audio. Datos simulados: la cadena simulada del servidor y latidos de NEXUSWAVE-TEST.",
            "Konsole in dunkler Darstellung: Knotenliste und Audiokette. Simulierte Daten: die simulierte Kette des Servers und Heartbeats von NEXUSWAVE-TEST.",
            "Console en apparence sombre : liste des nœuds et chaîne audio. Données simulées : la chaîne simulée du serveur et les battements de NEXUSWAVE-TEST.",
            "Console in tema scuro: elenco dei nodi e catena audio. Dati simulati: la catena simulata del server e gli heartbeat di NEXUSWAVE-TEST.",
            "ダークテーマのコンソール。ノード一覧とオーディオチェーン。データは模擬です（サーバーの模擬チェーンと NEXUSWAVE-TEST のハートビート）。",
            "深色外观的控制台：节点列表与音频链。数据为模拟：服务器的模拟链和 NEXUSWAVE-TEST 发出的心跳。",
            "Consola com o aspeto escuro: lista de nós e cadeia de áudio. Dados simulados: a cadeia simulada do servidor e sinais de vida do NEXUSWAVE-TEST.",
        ]),
        ("studio-light.png", 80, [
            "The same screen in the light look, with simulated data.",
            "La misma pantalla con el aspecto claro, con datos simulados.",
            "Derselbe Bildschirm in heller Darstellung, mit simulierten Daten.",
            "Le même écran en apparence claire, avec des données simulées.",
            "La stessa schermata in tema chiaro, con dati simulati.",
            "同じ画面のライトテーマ（模擬データ）。",
            "同一界面的浅色外观，数据为模拟。",
            "O mesmo ecrã com o aspeto claro, com dados simulados.",
        ]),
        ("studio-phone.png", 40, [
            "At the width of a phone, with simulated data.",
            "Al ancho de un teléfono, con datos simulados.",
            "In Telefonbreite, mit simulierten Daten.",
            "À la largeur d'un téléphone, avec des données simulées.",
            "Alla larghezza di un telefono, con dati simulati.",
            "スマートフォンの幅での表示（模擬データ）。",
            "手机宽度下的显示，数据为模拟。",
            "À largura de um telemóvel, com dados simulados.",
        ]),
    ],
    "SERVER": [
        ("server-api.png", 100, [
            "Real answers of the server, rendered as an image. Simulated data: its simulated chain and heartbeats from NEXUSWAVE-TEST.",
            "Respuestas reales del servidor, pasadas a imagen. Datos simulados: su cadena simulada y latidos de NEXUSWAVE-TEST.",
            "Echte Antworten des Servers, als Bild dargestellt. Simulierte Daten: seine simulierte Kette und Heartbeats von NEXUSWAVE-TEST.",
            "Réponses réelles du serveur, mises en image. Données simulées : sa chaîne simulée et les battements de NEXUSWAVE-TEST.",
            "Risposte reali del server, rese come immagine. Dati simulati: la sua catena simulata e gli heartbeat di NEXUSWAVE-TEST.",
            "サーバーの実際の応答を画像にしたものです。データは模擬です（サーバーの模擬チェーンと NEXUSWAVE-TEST のハートビート）。",
            "服务器的真实响应，渲染为图片。数据为模拟：其模拟链和 NEXUSWAVE-TEST 发出的心跳。",
            "Respostas reais do servidor, apresentadas como imagem. Dados simulados: a sua cadeia simulada e sinais de vida do NEXUSWAVE-TEST.",
        ]),
    ],
    "SDK": [
        ("sdk-chain-example.png", 100, [
            "Real output of examples/chain.py against the server, with simulated data.",
            "Salida real de examples/chain.py contra el servidor, con datos simulados.",
            "Echte Ausgabe von examples/chain.py gegen den Server, mit simulierten Daten.",
            "Sortie réelle de examples/chain.py face au serveur, avec des données simulées.",
            "Output reale di examples/chain.py verso il server, con dati simulati.",
            "サーバーに対して実行した examples/chain.py の実際の出力（模擬データ）。",
            "examples/chain.py 连接服务器的真实输出，数据为模拟。",
            "Saída real de examples/chain.py contra o servidor, com dados simulados.",
        ]),
    ],
    "TEST": [
        ("test-simulator.png", 100, [
            "Real output of the simulator: every message it prints is simulated.",
            "Salida real del simulador: todos los mensajes que escribe son simulados.",
            "Echte Ausgabe des Simulators: jede ausgegebene Meldung ist simuliert.",
            "Sortie réelle du simulateur : tous les messages qu'il écrit sont simulés.",
            "Output reale del simulatore: ogni messaggio scritto è simulato.",
            "シミュレーターの実際の出力。出力されるメッセージはすべて模擬です。",
            "模拟器的真实输出：它打印的每条消息都是模拟的。",
            "Saída real do simulador: todas as mensagens que escreve são simuladas.",
        ]),
    ],
    "TOOLS": [
        ("tools-report.png", 100, [
            "Real output of the report and the check over the repositories of the family.",
            "Salida real del informe y de la comprobación sobre los repositorios de la familia.",
            "Echte Ausgabe von Bericht und Prüfung über die Repositorys der Familie.",
            "Sortie réelle du rapport et de la vérification sur les dépôts de la famille.",
            "Output reale del rapporto e del controllo sui repository della famiglia.",
            "ファミリーの各リポジトリに対するレポートとチェックの実際の出力。",
            "对本系列各仓库执行报告与检查的真实输出。",
            "Saída real do relatório e da verificação sobre os repositórios da família.",
        ]),
    ],
    "MONITORING": [
        ("monitoring-alarm.png", 100, [
            "Real output of the command that tries an alarm rule, with made-up readings.",
            "Salida real de la orden que prueba una regla de alarma, con lecturas inventadas.",
            "Echte Ausgabe des Befehls, der eine Alarmregel erprobt, mit erfundenen Messwerten.",
            "Sortie réelle de la commande qui essaie une règle d'alarme, avec des mesures inventées.",
            "Output reale del comando che prova una regola di allarme, con letture inventate.",
            "アラーム規則を試すコマンドの実際の出力（値は作成したものです）。",
            "试用告警规则命令的真实输出，读数为构造值。",
            "Saída real do comando que experimenta uma regra de alarme, com leituras inventadas.",
        ]),
    ],
    "NETWORK": [
        ("network-policy.png", 100, [
            "Real output of the address check with example addresses; it opens no connection.",
            "Salida real de la comprobación de direcciones con direcciones de ejemplo; no abre ninguna conexión.",
            "Echte Ausgabe der Adressprüfung mit Beispieladressen; es wird keine Verbindung geöffnet.",
            "Sortie réelle de la vérification d'adresses avec des adresses d'exemple ; aucune connexion n'est ouverte.",
            "Output reale del controllo degli indirizzi con indirizzi di esempio; non apre alcuna connessione.",
            "例のアドレスを使ったアドレス確認の実際の出力。接続は行いません。",
            "使用示例地址进行地址检查的真实输出；不建立任何连接。",
            "Saída real da verificação de endereços com endereços de exemplo; não abre qualquer ligação.",
        ]),
    ],
    "AUDIO-DSP": [
        ("audio-dsp-measurements.png", 100, [
            "First lines of the measurements of the composite the generator writes. A simulation on a PC: nothing was measured on equipment.",
            "Primeras líneas de las medidas de la señal compuesta que escribe el generador. Simulación en un PC: no se midió nada en equipos.",
            "Erste Zeilen der Messungen des vom Generator geschriebenen Multiplexsignals. Simulation am PC: an Geräten wurde nichts gemessen.",
            "Premières lignes des mesures du signal composite écrit par le générateur. Simulation sur PC : rien n'a été mesuré sur du matériel.",
            "Prime righe delle misure del segnale composito scritto dal generatore. Simulazione su PC: nulla è stato misurato su apparecchi.",
            "ジェネレーターが書き出すコンポジット信号の測定結果の先頭部分。PC上のシミュレーションで、実機では測定していません。",
            "生成器写出的复合信号测量结果的前几行。PC 上的仿真：未在设备上测量。",
            "Primeiras linhas das medições do sinal composto que o gerador escreve. Simulação num PC: nada foi medido em equipamento.",
        ]),
    ],
    "UI": [
        ("ui-chain-view.png", 70, [
            "The chain view component rendered in a test page, with example stages.",
            "El componente de vista de cadena dibujado en una página de prueba, con etapas de ejemplo.",
            "Die Komponente der Kettenansicht in einer Testseite, mit Beispielstufen.",
            "Le composant de vue de chaîne affiché dans une page d'essai, avec des étages d'exemple.",
            "Il componente di vista della catena in una pagina di prova, con stadi di esempio.",
            "テストページに表示したチェーン表示コンポーネント（段階は例です）。",
            "在测试页面中渲染的链视图组件，环节为示例。",
            "O componente de vista da cadeia apresentado numa página de teste, com etapas de exemplo.",
        ]),
    ],
    "HMI-LOCAL": [("hmi-panel.png", 50, _PANEL)],
    "NODE-IP-MPX": [("ip-mpx-panel.png", 50, _PANEL)],
    "UPDATER": [
        ("updater-window.png", 100, [
            "The updater window with the family cloned side by side on a test machine.",
            "La ventana del actualizador con la familia clonada junta en una máquina de pruebas.",
            "Das Fenster des Updaters mit der nebeneinander geklonten Familie auf einem Testrechner.",
            "La fenêtre du programme de mise à jour avec la famille clonée côte à côte sur une machine d'essai.",
            "La finestra dell'aggiornatore con la famiglia clonata fianco a fianco su una macchina di prova.",
            "テスト用マシンにファミリー全体を並べてクローンしたときのアップデーター画面。",
            "在测试机上将整个系列并排克隆后的更新器窗口。",
            "A janela do atualizador com a família clonada lado a lado numa máquina de testes.",
        ]),
        ("updater-about.png", 100, [
            "The About window of the updater.",
            "La ventana Acerca de del actualizador.",
            "Das Info-Fenster des Updaters.",
            "La fenêtre À propos du programme de mise à jour.",
            "La finestra Informazioni dell'aggiornatore.",
            "アップデーターのバージョン情報ウィンドウ。",
            "更新器的“关于”窗口。",
            "A janela Acerca de do atualizador.",
        ]),
    ],
    "ANDROID": [("android-app.png", 35, _EMULATOR)],
    "WATCH-ANDROID": [("watch-app.png", 35, _EMULATOR)],
}


def section(key: str, index: int) -> str:
    """The Markdown section of a repository, or an empty text when it has no pictures."""
    shots = SHOTS.get(key)
    if not shots:
        return ""
    body = "\n\n".join(
        f'<p align="center">\n  <img src="docs/screenshots/{name}" alt="{captions[index]}" width="{width}%">\n</p>\n\n<p align="center"><em>{captions[index]}</em></p>'
        for name, width, captions in shots)
    return f"\n\n## {TITLE[index]}\n\n{body}"
