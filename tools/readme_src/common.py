"""NEXUSWAVE - the parts of the README that every repository shares, in eight languages.

Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>. GPL-3.0-or-later.
Order of the languages: en, spa, deu, fra, ita, jpn, zho, por.
"""

SUFFIXES = ["", "_spa", "_deu", "_fra", "_ita", "_jpn", "_zho", "_por"]
LANGUAGE_NAMES = ["English", "Español", "Deutsch", "Français", "Italiano", "日本語", "简体中文", "Português"]

TITLES = {
    "overview": ["Overview", "Resumen", "Überblick", "Vue d'ensemble", "Panoramica", "概要", "概述", "Resumo"],
    "status": ["Project status", "Estado del proyecto", "Projektstatus", "État du projet", "Stato del progetto", "プロジェクトの状況", "项目状态", "Estado do projeto"],
    "scope": ["Planned scope", "Alcance previsto", "Geplanter Umfang", "Périmètre prévu", "Ambito previsto", "予定する範囲", "计划范围", "Âmbito previsto"],
    "architecture": ["Architecture", "Arquitectura", "Architektur", "Architecture", "Architettura", "アーキテクチャ", "架构", "Arquitetura"],
    "structure": ["Repository structure", "Estructura del repositorio", "Aufbau des Repositorys", "Structure du dépôt", "Struttura del repository", "リポジトリの構成", "仓库结构", "Estrutura do repositório"],
    "start": ["Getting started", "Primeros pasos", "Erste Schritte", "Démarrage", "Per iniziare", "使い始める", "快速开始", "Primeiros passos"],
    "rules": ["Ground rules", "Reglas básicas", "Grundregeln", "Règles de base", "Regole di base", "基本ルール", "基本规则", "Regras básicas"],
    "related": ["Related repositories", "Repositorios relacionados", "Verwandte Repositorys", "Dépôts liés", "Repository collegati", "関連リポジトリ", "相关仓库", "Repositórios relacionados"],
    "license": ["License", "Licencia", "Lizenz", "Licence", "Licenza", "ライセンス", "许可证", "Licença"],
}

PLATFORM = [
    "NEXUSWAVE is a modular platform of nodes, subsystems and tools to generate, process, distribute, monitor and control analog FM broadcast. It works with MPX baseband; it does not generate or amplify RF.",
    "NEXUSWAVE es una plataforma modular de nodos, subsistemas y herramientas para generar, procesar, distribuir, supervisar y controlar radiodifusión FM analógica. Trabaja con MPX en banda base; no genera ni amplifica RF.",
    "NEXUSWAVE ist eine modulare Plattform aus Knoten, Teilsystemen und Werkzeugen, um analogen UKW-Rundfunk zu erzeugen, zu verarbeiten, zu verteilen, zu überwachen und zu steuern. Sie arbeitet mit MPX im Basisband; sie erzeugt und verstärkt kein HF-Signal.",
    "NEXUSWAVE est une plateforme modulaire de nœuds, de sous-systèmes et d'outils pour générer, traiter, distribuer, surveiller et contrôler la radiodiffusion FM analogique. Elle travaille en MPX bande de base ; elle ne génère ni n'amplifie de RF.",
    "NEXUSWAVE è una piattaforma modulare di nodi, sottosistemi e strumenti per generare, elaborare, distribuire, sorvegliare e controllare la radiodiffusione FM analogica. Lavora con MPX in banda base; non genera né amplifica RF.",
    "NEXUSWAVEは、アナログFM放送を生成、処理、配信、監視、制御するためのノード、サブシステム、ツールからなるモジュール式プラットフォームです。MPXベースバンドを扱い、RFの生成や増幅は行いません。",
    "NEXUSWAVE 是用于生成、处理、分发、监测和控制模拟调频广播的模块化平台，由节点、子系统和工具组成。它处理 MPX 基带信号，不产生也不放大射频。",
    "O NEXUSWAVE é uma plataforma modular de nós, subsistemas e ferramentas para gerar, processar, distribuir, supervisionar e controlar a radiodifusão FM analógica. Trabalha com MPX em banda base; não gera nem amplifica RF.",
]

HONESTY = [
    "**Where it stands:** version 0.0.1 is an early version. What exists is a first structure with its tests; the features described below are planned. Nothing has been tried on real hardware.",
    "**Dónde está:** la versión 0.0.1 es una versión inicial. Lo que existe es una primera estructura con sus pruebas; las funciones descritas abajo están previstas. Nada se ha probado en hardware real.",
    "**Stand:** Version 0.0.1 ist eine frühe Version. Vorhanden ist eine erste Struktur mit ihren Tests; die unten beschriebenen Funktionen sind geplant. Nichts wurde auf echter Hardware erprobt.",
    "**Où en est le projet :** la version 0.0.1 est une première version. Il existe une première structure avec ses tests ; les fonctions décrites ci-dessous sont prévues. Rien n'a été essayé sur du matériel réel.",
    "**A che punto è:** la versione 0.0.1 è una versione iniziale. Esiste una prima struttura con i suoi test; le funzioni descritte sotto sono previste. Nulla è stato provato su hardware reale.",
    "**現状:** バージョン0.0.1は初期版です。最初の構成とそのテストがあり、以下の機能は予定です。実機では何も試していません。",
    "**现状：** 0.0.1 版本是早期版本。目前有初步结构及其测试；下述功能均为计划内容。尚未在真实硬件上做任何试验。",
    "**Ponto da situação:** a versão 0.0.1 é uma versão inicial. O que existe é uma primeira estrutura com os seus testes; as funções descritas abaixo estão previstas. Nada foi experimentado em hardware real.",
]

STATUS_HEAD = [["Area", "State", "What it means here"], ["Área", "Estado", "Qué significa aquí"], ["Bereich", "Stand", "Bedeutung"],
               ["Domaine", "État", "Signification"], ["Area", "Stato", "Cosa significa"], ["項目", "状態", "意味"], ["领域", "状态", "含义"], ["Área", "Estado", "O que significa aqui"]]

LEGEND = [
    "🟢 Done and verified · 🟡 Works, with known limits · 🟠 Partly done or not verified yet · 🔴 Not done",
    "🟢 Hecho y verificado · 🟡 Funciona, con límites conocidos · 🟠 Hecho en parte o sin verificar · 🔴 Sin hacer",
    "🟢 Fertig und geprüft · 🟡 Funktioniert mit bekannten Grenzen · 🟠 Teilweise oder ungeprüft · 🔴 Nicht vorhanden",
    "🟢 Fait et vérifié · 🟡 Fonctionne avec des limites connues · 🟠 Partiel ou non vérifié · 🔴 Pas fait",
    "🟢 Fatto e verificato · 🟡 Funziona con limiti noti · 🟠 Parziale o non verificato · 🔴 Non fatto",
    "🟢 完了・検証済み · 🟡 既知の制限付きで動作 · 🟠 一部のみ、または未検証 · 🔴 未対応",
    "🟢 已完成并验证 · 🟡 可用但有已知限制 · 🟠 部分完成或未验证 · 🔴 未完成",
    "🟢 Feito e verificado · 🟡 Funciona, com limites conhecidos · 🟠 Feito em parte ou por verificar · 🔴 Por fazer",
]

# (light, [area names], [meaning])
STATUS_ROWS = [
    ("🟠", ["Software", "Software", "Software", "Logiciel", "Software", "ソフトウェア", "软件", "Software"],
     ["A first minimal version; the planned features are not written.", "Primera versión mínima; las funciones previstas no están escritas.", "Erste minimale Version; die geplanten Funktionen fehlen.",
      "Première version minimale ; les fonctions prévues ne sont pas écrites.", "Prima versione minima; le funzioni previste non sono scritte.", "最小限の初期版。予定の機能は未実装です。", "最小初版；计划功能尚未编写。", "Primeira versão mínima; as funções previstas não estão escritas."]),
    ("🟠", ["Tests", "Pruebas", "Tests", "Tests", "Test", "テスト", "测试", "Testes"],
     ["Tests cover only this first version.", "Las pruebas cubren solo esta primera versión.", "Die Tests decken nur diese erste Version ab.", "Les tests ne couvrent que cette première version.",
      "I test coprono solo questa prima versione.", "テストはこの初期版のみが対象です。", "测试仅覆盖这一初版。", "Os testes cobrem apenas esta primeira versão."]),
    ("🔴", ["Hardware", "Hardware", "Hardware", "Matériel", "Hardware", "ハードウェア", "硬件", "Hardware"],
     ["Nothing has run on real hardware.", "Nada ha funcionado en hardware real.", "Nichts lief auf echter Hardware.", "Rien n'a tourné sur du matériel réel.",
      "Nulla è stato eseguito su hardware reale.", "実機では何も動かしていません。", "尚未在真实硬件上运行。", "Nada correu em hardware real."]),
    ("🟠", ["Documentation", "Documentación", "Dokumentation", "Documentation", "Documentazione", "ドキュメント", "文档", "Documentação"],
     ["Eight READMEs and first notes; it will grow with the code.", "Ocho README y primeras notas; crecerá con el código.", "Acht README und erste Notizen; wächst mit dem Code.", "Huit README et premières notes ; elle grandira avec le code.",
      "Otto README e prime note; crescerà con il codice.", "8言語のREADMEと初期メモ。コードとともに拡充します。", "八种语言的 README 和初步说明，将随代码扩充。", "Oito README e primeiras notas; crescerá com o código."]),
]

MODULES_LABEL = ["Main parts", "Partes principales", "Hauptbestandteile", "Parties principales", "Parti principali", "主な構成要素", "主要组成部分", "Partes principais"]

START_TEXT = [
    "Clone the repository and run the check and the tests (Python 3.11 or newer; the other tools depend on the language of the repository):",
    "Clona el repositorio y ejecuta la comprobación y las pruebas (Python 3.11 o superior; el resto de herramientas depende del lenguaje del repositorio):",
    "Repository klonen, dann Prüfung und Tests ausführen (Python 3.11 oder neuer; die übrigen Werkzeuge hängen von der Sprache des Repositorys ab):",
    "Clonez le dépôt puis lancez le contrôle et les tests (Python 3.11 ou plus récent ; les autres outils dépendent du langage du dépôt) :",
    "Clona il repository ed esegui il controllo e i test (Python 3.11 o superiore; gli altri strumenti dipendono dal linguaggio del repository):",
    "リポジトリをクローンし、検査とテストを実行します（Python 3.11以降。その他のツールはリポジトリの言語によります）。",
    "克隆仓库后运行检查和测试（需要 Python 3.11 或更高版本；其他工具取决于仓库所用语言）：",
    "Clone o repositório e execute a verificação e os testes (Python 3.11 ou superior; as restantes ferramentas dependem da linguagem do repositório):",
]

RULES = [
    ["Nothing here is validated on real hardware; results come from documents, tests or simulators.", "Critical protections are physical or in an independent controller; no role or command overrides them, and every node keeps local autonomy.", "Use a dummy load or no RF stage on the bench and follow the law of your country."],
    ["Nada de aquí está validado en hardware real; los resultados proceden de documentos, pruebas o simuladores.", "Las protecciones críticas son físicas o de un controlador independiente; ningún rol ni comando las anula y cada nodo conserva autonomía local.", "En el banco, usa carga ficticia o ninguna etapa de RF y cumple la ley de tu país."],
    ["Nichts hier ist auf echter Hardware validiert; Ergebnisse stammen aus Dokumenten, Tests oder Simulatoren.", "Kritische Schutzfunktionen sind physisch oder in einer unabhängigen Steuerung; keine Rolle und kein Befehl setzt sie außer Kraft, und jeder Knoten bleibt eigenständig.", "Am Prüfstand mit Kunstlast oder ohne HF-Stufe arbeiten und die Gesetze des Landes einhalten."],
    ["Rien ici n'est validé sur du matériel réel ; les résultats viennent de documents, de tests ou de simulateurs.", "Les protections critiques sont physiques ou dans un contrôleur indépendant ; aucun rôle ni commande ne les annule, et chaque nœud reste autonome.", "Au banc, utilisez une charge fictive ou aucun étage RF et respectez la loi de votre pays."],
    ["Qui nulla è validato su hardware reale; i risultati vengono da documenti, test o simulatori.", "Le protezioni critiche sono fisiche o in un controllore indipendente; nessun ruolo o comando le esclude e ogni nodo resta autonomo.", "Al banco usa un carico fittizio o nessuno stadio RF e rispetta la legge del tuo paese."],
    ["ここにあるものは実機で検証していません。結果は文書、テスト、シミュレーターによるものです。", "重要な保護は物理回路か独立した制御器が担い、どの権限やコマンドでも無効にできません。各ノードは自律性を保ちます。", "ベンチではダミーロードを使うかRF段を接続せず、国の法令を守ってください。"],
    ["本仓库内容未在真实硬件上验证；结果来自文档、测试或模拟器。", "关键保护由物理电路或独立控制器实现，任何角色或命令都不能取代；每个节点保持本地自治。", "台架试验请使用假负载或不接射频级，并遵守所在国家的法律。"],
    ["Nada aqui está validado em hardware real; os resultados vêm de documentos, testes ou simuladores.", "As proteções críticas são físicas ou de um controlador independente; nenhuma função ou comando as anula e cada nó mantém autonomia local.", "Na bancada, use carga fictícia ou nenhum andar de RF e cumpra a lei do seu país."],
]

LICENSE_TEXT = [
    "{license}. See [LICENSE](LICENSE). Check the licences of third-party code before reusing it.",
    "{license}. Ver [LICENSE](LICENSE). Revisa las licencias del código de terceros antes de reutilizarlo.",
    "{license}. Siehe [LICENSE](LICENSE). Lizenzen von Drittcode vor der Wiederverwendung prüfen.",
    "{license}. Voir [LICENSE](LICENSE). Vérifiez les licences du code tiers avant de le réutiliser.",
    "{license}. Vedi [LICENSE](LICENSE). Controlla le licenze del codice di terzi prima di riutilizzarlo.",
    "{license}。[LICENSE](LICENSE)を参照。第三者のコードを再利用する前にライセンスを確認してください。",
    "{license}。见 [LICENSE](LICENSE)。复用第三方代码前请检查其许可证。",
    "{license}. Ver [LICENSE](LICENSE). Verifique as licenças do código de terceiros antes de o reutilizar.",
]

BRAND_NOTE = [
    "The DT monogram of the logo belongs to Digit@lion Technologies.",
    "El monograma DT del logo es de Digit@lion Technologies.",
    "Das DT-Monogramm des Logos gehört zu Digit@lion Technologies.",
    "Le monogramme DT du logo est celui de Digit@lion Technologies.",
    "Il monogramma DT del logo è di Digit@lion Technologies.",
    "ロゴのDTモノグラムはDigit@lion Technologiesのものです。",
    "标志中的 DT 字母组合属于 Digit@lion Technologies。",
    "O monograma DT do logótipo é da Digit@lion Technologies.",
]

# ---- the updater is written and tested, unlike the skeletons: its own honesty line, title and state rows ------------------------------------------
UPDATER_SCOPE = ["What it does", "Qué hace", "Was es tut", "Ce qu'il fait", "Cosa fa", "できること", "功能", "O que faz"]

UPDATER_HONESTY = [
    "**Where it stands:** version 0.0.1. The update engine, the command line and the windows are tried only with automated tests. The public release key is pinned: the release channel installs only releases signed with it, and no installation from one has been tried. Nothing has been tried on real hardware.",
    "**Dónde está:** versión 0.0.1. El motor de actualización, la línea de comandos y las ventanas solo se han probado con pruebas automáticas. La clave pública de releases está fijada: el canal de releases solo instala las firmadas con ella, y no se ha probado a instalar ninguna. Nada se ha probado en hardware real.",
    "**Stand:** Version 0.0.1. Update-Engine, Kommandozeile und Fenster sind nur mit automatischen Tests erprobt. Der öffentliche Release-Schlüssel ist festgelegt: Der Release-Kanal installiert nur damit signierte Releases, und noch keine Installation daraus wurde erprobt. Nichts wurde auf echter Hardware erprobt.",
    "**Où en est le projet :** version 0.0.1. Le moteur de mise à jour, la ligne de commande et les fenêtres n'ont été essayés qu'avec des tests automatiques. La clé publique de release est épinglée : le canal des releases n'installe que celles signées avec elle, et aucune installation n'a été essayée. Rien n'a été essayé sur du matériel réel.",
    "**A che punto è:** versione 0.0.1. Il motore di aggiornamento, la riga di comando e le finestre sono provati solo con test automatici. La chiave pubblica di release è fissata: il canale delle release installa solo quelle firmate con essa, e nessuna installazione è stata provata. Nulla è stato provato su hardware reale.",
    "**現状:** バージョン0.0.1。更新エンジン、コマンドライン、ウィンドウは自動テストでのみ試しています。リリース用の公開鍵は固定済みで、リリースチャネルはその鍵で署名されたリリースのみをインストールします。実際のインストールはまだ試していません。実機では何も試していません。",
    "**现状：** 0.0.1 版本。更新引擎、命令行和窗口仅通过自动化测试验证。发布公钥已固定：发布通道只安装用它签名的发布版本，且尚未试过任何实际安装。尚未在真实硬件上做任何试验。",
    "**Ponto da situação:** versão 0.0.1. O motor de atualização, a linha de comandos e as janelas só foram experimentados com testes automáticos. A chave pública de releases está fixada: o canal de releases só instala as assinadas com ela, e nenhuma instalação foi experimentada. Nada foi experimentado em hardware real.",
]

_WRITTEN = ["Written; tried only with automated tests.", "Escrito; solo probado con pruebas automáticas.", "Geschrieben; nur mit automatischen Tests erprobt.",
            "Écrit ; essayé seulement avec des tests automatiques.", "Scritto; provato solo con test automatici.", "実装済み。自動テストでのみ確認。", "已编写，仅通过自动化测试。",
            "Escrito; só experimentado com testes automáticos."]
_TESTED = ["Temporary repositories and fake answers; no release of the family has been installed.", "Repositorios temporales y respuestas simuladas; no se ha instalado ninguna release de la familia.",
           "Temporäre Repositorys und simulierte Antworten; kein Release der Familie wurde installiert.", "Dépôts temporaires et réponses simulées ; aucune release de la famille n'a été installée.",
           "Repository temporanei e risposte simulate; nessuna release della famiglia è stata installata.", "一時リポジトリと模擬応答による確認。ファミリーのリリースは未インストール。",
           "使用临时仓库和模拟应答；从未安装过本系列的发布版本。", "Repositórios temporários e respostas simuladas; nenhuma release da família foi instalada."]
UPDATER_STATUS_ROWS = [("🟠", STATUS_ROWS[0][1], _WRITTEN), ("🟠", STATUS_ROWS[1][1], _TESTED), STATUS_ROWS[2], STATUS_ROWS[3]]


# ---- AUDIO-DSP has a first prototype: its own honesty line and state rows ---------------------------------------------------------------------------
AUDIO_DSP_HONESTY = [
    "**Where it stands:** version 0.0.1. There is a first generation prototype, stereo MPX with pilot and basic RDS, measured only in simulation on a PC. Nothing has been tried on real hardware.",
    "**Dónde está:** versión 0.0.1. Hay un primer prototipo de generación, MPX estéreo con piloto y RDS básico, medido solo en simulación en un PC. Nada se ha probado en hardware real.",
    "**Stand:** Version 0.0.1. Es gibt einen ersten Prototyp der Erzeugung, Stereo-MPX mit Pilotton und einfachem RDS, nur in der Simulation am PC gemessen. Nichts wurde auf echter Hardware erprobt.",
    "**Où en est le projet :** version 0.0.1. Il existe un premier prototype de génération, MPX stéréo avec pilote et RDS de base, mesuré uniquement en simulation sur PC. Rien n'a été essayé sur du matériel réel.",
    "**A che punto è:** versione 0.0.1. Esiste un primo prototipo di generazione, MPX stereo con pilota e RDS di base, misurato solo in simulazione su PC. Nulla è stato provato su hardware reale.",
    "**現状:** バージョン0.0.1。パイロット信号と基本RDSを持つステレオMPX生成の最初の試作があり、PC上のシミュレーションでのみ測定しています。実機では何も試していません。",
    "**现状：** 0.0.1 版本。已有首个生成原型：带导频和基本 RDS 的立体声 MPX，仅在 PC 仿真中测量过。尚未在真实硬件上做任何试验。",
    "**Ponto da situação:** versão 0.0.1. Existe um primeiro protótipo de geração, MPX estéreo com piloto e RDS básico, medido apenas em simulação num PC. Nada foi experimentado em hardware real.",
]

AUDIO_DSP_STATUS_ROWS = [
    ("🟠", STATUS_ROWS[0][1],
     ["Prototype: stereo MPX with pilot and basic RDS, from sources at 44.1, 48, 88.2, 96 kHz or the composite rate. Optional peak limiter, off by default. Full RDS not yet.",
      "Prototipo: MPX estéreo con piloto y RDS básico, desde fuentes a 44,1, 48, 88,2, 96 kHz o la frecuencia del compuesto. Limitador de picos opcional, apagado por defecto. Falta el RDS completo.",
      "Prototyp: Stereo-MPX mit Pilotton und einfachem RDS, aus Quellen mit 44,1, 48, 88,2, 96 kHz oder der Composite-Rate. Optionaler Spitzenbegrenzer, standardmäßig aus. Vollständiges RDS fehlt noch.",
      "Prototype : MPX stéréo avec pilote et RDS de base, à partir de sources à 44,1, 48, 88,2, 96 kHz ou à la fréquence du composite. Limiteur de crêtes optionnel, désactivé par défaut. Pas encore de RDS complet.",
      "Prototipo: MPX stereo con pilota e RDS di base, da sorgenti a 44,1, 48, 88,2, 96 kHz o alla frequenza del composito. Limitatore di picco opzionale, spento per impostazione predefinita. Manca l'RDS completo.",
      "試作: パイロット信号と基本RDSを持つステレオMPX。音源は44.1 kHz、48 kHz、88.2 kHz、96 kHz、またはコンポジットのレートに対応。ピークリミッターは任意で、初期状態ではオフです。完全なRDSは未実装です。",
      "原型：带导频和基本 RDS 的立体声 MPX，音源采样率可为 44.1、48、88.2、96 kHz 或复合信号采样率。峰值限幅器为可选项，默认关闭。尚无完整 RDS。",
      "Protótipo: MPX estéreo com piloto e RDS básico, a partir de fontes a 44,1, 48, 88,2, 96 kHz ou à frequência do composto. Limitador de picos opcional, desligado por omissão. Falta o RDS completo."]),
    ("🟠", STATUS_ROWS[1][1],
     ["Unit tests and automatic measurements on synthetic signals; no third-party receiver or instrument.",
      "Pruebas unitarias y medidas automáticas con señales sintéticas; sin receptor ni instrumento ajeno.",
      "Unit-Tests und automatische Messungen an synthetischen Signalen; kein fremder Empfänger oder Messgerät.",
      "Tests unitaires et mesures automatiques sur des signaux synthétiques ; aucun récepteur ni instrument tiers.",
      "Test unitari e misure automatiche su segnali sintetici; nessun ricevitore o strumento di terzi.",
      "単体テストと合成信号による自動測定。第三者の受信機や測定器では未確認です。",
      "单元测试和基于合成信号的自动测量；尚未使用第三方接收机或仪器。",
      "Testes unitários e medições automáticas com sinais sintéticos; sem recetor nem instrumento de terceiros."]),
    STATUS_ROWS[2],
    ("🟠", STATUS_ROWS[3][1],
     ["Eight READMEs and notes on the pipeline, the levels, the interfaces and the simulated measurements.",
      "Ocho README y notas sobre la cadena, los niveles, las interfaces y las medidas simuladas.",
      "Acht README und Notizen zu Signalkette, Pegeln, Schnittstellen und simulierten Messungen.",
      "Huit README et des notes sur la chaîne, les niveaux, les interfaces et les mesures simulées.",
      "Otto README e note sulla catena, i livelli, le interfacce e le misure simulate.",
      "8言語のREADMEと、処理の流れ、レベル、インターフェース、シミュレーション測定の資料。",
      "八种语言的 README，以及处理链、电平、接口和仿真测量的说明。",
      "Oito README e notas sobre a cadeia, os níveis, as interfaces e as medições simuladas."]),
]

# The repositories whose state is no longer the one of a skeleton.
HONESTY_BY_REPO = {"UPDATER": UPDATER_HONESTY, "AUDIO-DSP": AUDIO_DSP_HONESTY}
STATUS_BY_REPO = {"UPDATER": UPDATER_STATUS_ROWS, "AUDIO-DSP": AUDIO_DSP_STATUS_ROWS}
