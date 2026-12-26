"""NEXUSWAVE - the maturity of a manifest, and what has been seen on real hardware (evidence `bench` or `field`).

Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>. GPL-3.0-or-later.
Order of the languages: en, spa, deu, fra, ita, jpn, zho, por.
"""
from __future__ import annotations

ON_HARDWARE = ("bench", "field")

# The first paragraph of the README of a repository seen on a bench; 0.0.1 is replaced by the version of its manifest.
BENCH_HONESTY = {
    "HMI-LOCAL": [
        "**Where it stands:** version 0.0.1. On a bench, the firmware written to a 7-inch ESP32-P4 screen starts and shows its pages. No transmitter or node is connected to it, so no value on the screen comes from radio equipment; the rest is tried with host tests and a screen simulator.",
        "**Dónde está:** versión 0.0.1. En banco, el firmware grabado en una pantalla ESP32-P4 de 7 pulgadas arranca y muestra sus páginas. No tiene conectado ningún transmisor ni nodo, así que ningún valor de la pantalla viene de un equipo de radio; lo demás está probado con pruebas en PC y un simulador de pantalla.",
        "**Stand:** Version 0.0.1. Am Prüftisch startet die auf einen 7-Zoll-Bildschirm mit ESP32-P4 geschriebene Firmware und zeigt ihre Seiten. Weder Sender noch Knoten sind angeschlossen, daher stammt kein Wert auf dem Bildschirm von Funktechnik; alles Weitere ist mit Host-Tests und einem Bildschirmsimulator erprobt.",
        "**Où en est le projet :** version 0.0.1. Au banc, le micrologiciel écrit sur un écran ESP32-P4 de 7 pouces démarre et affiche ses pages. Aucun émetteur ni nœud n'y est relié, donc aucune valeur à l'écran ne provient d'un équipement radio ; le reste est éprouvé par des tests sur PC et un simulateur d'écran.",
        "**A che punto è:** versione 0.0.1. Al banco, il firmware scritto su uno schermo ESP32-P4 da 7 pollici si avvia e mostra le sue pagine. Non vi è collegato alcun trasmettitore o nodo, quindi nessun valore sullo schermo proviene da apparati radio; il resto è provato con test su PC e un simulatore di schermo.",
        "**現状:** バージョン 0.0.1。ベンチでは、7 インチの ESP32-P4 画面に書き込んだファームウェアが起動し、各ページを表示します。送信機やノードは接続していないため、画面の値はどれも無線機器から得たものではありません。その他の部分は PC 上のテストと画面シミュレーターで確認しています。",
        "**当前状态：** 版本 0.0.1。在测试台上，写入 7 英寸 ESP32-P4 屏幕的固件能启动并显示页面。没有连接任何发射机或节点，因此屏幕上的数值都不来自无线电设备；其余部分通过 PC 测试和屏幕模拟器验证。",
        "**Em que ponto está:** versão 0.0.1. Em bancada, o firmware gravado num ecrã ESP32-P4 de 7 polegadas arranca e mostra as suas páginas. Não tem nenhum emissor nem nó ligado, por isso nenhum valor no ecrã vem de equipamento de rádio; o resto está testado com testes em PC e um simulador de ecrã.",
    ],
    "SERVER": [
        "**Where it stands:** version 0.0.1. On a bench, it runs on a Raspberry Pi Compute Module 5. The radio part is simulated: no node, transmitter or RF hardware is connected and no order has reached a real node; the features described below that are not written are planned.",
        "**Dónde está:** versión 0.0.1. En banco, funciona en una Raspberry Pi Compute Module 5. La parte de radio es simulada: no hay ningún nodo, transmisor ni hardware de RF conectado y ninguna orden ha llegado a un nodo real; las funciones descritas abajo que no están escritas están previstas.",
        "**Stand:** Version 0.0.1. Am Prüftisch läuft es auf einem Raspberry Pi Compute Module 5. Der Funkteil ist simuliert: Weder Knoten noch Sender noch HF-Hardware sind angeschlossen, und kein Befehl hat einen echten Knoten erreicht; die unten beschriebenen, noch nicht geschriebenen Funktionen sind geplant.",
        "**Où en est le projet :** version 0.0.1. Au banc, il fonctionne sur un Raspberry Pi Compute Module 5. La partie radio est simulée : aucun nœud, émetteur ni matériel RF n'est relié et aucun ordre n'a atteint un nœud réel ; les fonctions décrites ci-dessous qui ne sont pas écrites sont prévues.",
        "**A che punto è:** versione 0.0.1. Al banco, funziona su un Raspberry Pi Compute Module 5. La parte radio è simulata: non è collegato alcun nodo, trasmettitore o hardware RF e nessun comando ha raggiunto un nodo reale; le funzioni descritte sotto e non ancora scritte sono previste.",
        "**現状:** バージョン 0.0.1。ベンチでは Raspberry Pi Compute Module 5 上で動作しています。無線部分はシミュレーションで、ノード、送信機、RF ハードウェアは接続しておらず、実際のノードに届いた命令はありません。以下の説明のうち未実装の機能は予定です。",
        "**当前状态：** 版本 0.0.1。在测试台上，它运行于 Raspberry Pi Compute Module 5。无线部分为模拟：未连接任何节点、发射机或射频硬件，也没有任何命令到达过真实节点；下文中尚未编写的功能属于计划内容。",
        "**Em que ponto está:** versão 0.0.1. Em bancada, funciona num Raspberry Pi Compute Module 5. A parte de rádio é simulada: não há nenhum nó, emissor nem hardware de RF ligado e nenhuma ordem chegou a um nó real; as funções descritas abaixo que não estão escritas estão previstas.",
    ],
    "STUDIO": [
        "**Where it stands:** version 0.0.1. On a bench, it runs on a Raspberry Pi Compute Module 5 next to NEXUSWAVE-SERVER. The radio part is simulated: no node, transmitter or RF hardware is connected; the features described below that are not written are planned.",
        "**Dónde está:** versión 0.0.1. En banco, funciona en una Raspberry Pi Compute Module 5 junto a NEXUSWAVE-SERVER. La parte de radio es simulada: no hay ningún nodo, transmisor ni hardware de RF conectado; las funciones descritas abajo que no están escritas están previstas.",
        "**Stand:** Version 0.0.1. Am Prüftisch läuft es auf einem Raspberry Pi Compute Module 5 neben NEXUSWAVE-SERVER. Der Funkteil ist simuliert: Weder Knoten noch Sender noch HF-Hardware sind angeschlossen; die unten beschriebenen, noch nicht geschriebenen Funktionen sind geplant.",
        "**Où en est le projet :** version 0.0.1. Au banc, il fonctionne sur un Raspberry Pi Compute Module 5 à côté de NEXUSWAVE-SERVER. La partie radio est simulée : aucun nœud, émetteur ni matériel RF n'est relié ; les fonctions décrites ci-dessous qui ne sont pas écrites sont prévues.",
        "**A che punto è:** versione 0.0.1. Al banco, funziona su un Raspberry Pi Compute Module 5 accanto a NEXUSWAVE-SERVER. La parte radio è simulata: non è collegato alcun nodo, trasmettitore o hardware RF; le funzioni descritte sotto e non ancora scritte sono previste.",
        "**現状:** バージョン 0.0.1。ベンチでは NEXUSWAVE-SERVER と同じ Raspberry Pi Compute Module 5 上で動作しています。無線部分はシミュレーションで、ノード、送信機、RF ハードウェアは接続していません。以下の説明のうち未実装の機能は予定です。",
        "**当前状态：** 版本 0.0.1。在测试台上，它与 NEXUSWAVE-SERVER 一起运行于 Raspberry Pi Compute Module 5。无线部分为模拟：未连接任何节点、发射机或射频硬件；下文中尚未编写的功能属于计划内容。",
        "**Em que ponto está:** versão 0.0.1. Em bancada, funciona num Raspberry Pi Compute Module 5 junto ao NEXUSWAVE-SERVER. A parte de rádio é simulada: não há nenhum nó, emissor nem hardware de RF ligado; as funções descritas abaixo que não estão escritas estão previstas.",
    ],
}

_SCREEN_SEEN = ["Seen on a bench: the firmware starts on the screen and shows its pages. No radio equipment is connected.",
                "Visto en banco: el firmware arranca en la pantalla y muestra sus páginas. No hay equipo de radio conectado.",
                "Am Prüftisch gesehen: Die Firmware startet auf dem Bildschirm und zeigt ihre Seiten. Keine Funktechnik angeschlossen.",
                "Vu au banc : le micrologiciel démarre sur l'écran et affiche ses pages. Aucun équipement radio n'est relié.",
                "Visto al banco: il firmware si avvia sullo schermo e mostra le sue pagine. Nessun apparato radio è collegato.",
                "ベンチで確認: ファームウェアは画面で起動し、ページを表示します。無線機器は接続していません。",
                "测试台上已确认：固件在屏幕上启动并显示页面。未连接任何无线电设备。",
                "Visto em bancada: o firmware arranca no ecrã e mostra as suas páginas. Não há equipamento de rádio ligado."]
_CM5_SEEN = ["Seen on a bench: it runs on a Raspberry Pi Compute Module 5. The radio part is simulated.",
             "Visto en banco: funciona en una Raspberry Pi Compute Module 5. La parte de radio es simulada.",
             "Am Prüftisch gesehen: läuft auf einem Raspberry Pi Compute Module 5. Der Funkteil ist simuliert.",
             "Vu au banc : fonctionne sur un Raspberry Pi Compute Module 5. La partie radio est simulée.",
             "Visto al banco: funziona su un Raspberry Pi Compute Module 5. La parte radio è simulata.",
             "ベンチで確認: Raspberry Pi Compute Module 5 上で動作します。無線部分はシミュレーションです。",
             "测试台上已确认：运行于 Raspberry Pi Compute Module 5。无线部分为模拟。",
             "Visto em bancada: funciona num Raspberry Pi Compute Module 5. A parte de rádio é simulada."]
# What the Hardware row of the state table says.
BENCH_HARDWARE = {"HMI-LOCAL": _SCREEN_SEEN, "SERVER": _CM5_SEEN, "STUDIO": _CM5_SEEN}

# Replaces the first rule of the family on the pages of a repository seen on a bench.
BENCH_RULE = [
    "Only what the state above names has been seen on real hardware, on a bench; everything else comes from documents, tests or simulators.",
    "En hardware real, en banco, solo se ha visto lo que dice el estado de arriba; lo demás viene de documentos, pruebas o simuladores.",
    "Auf echter Hardware wurde nur am Prüftisch gesehen, was der Stand oben nennt; alles andere stammt aus Dokumenten, Tests oder Simulatoren.",
    "Seul ce que l'état ci-dessus indique a été vu sur du matériel réel, au banc ; le reste provient de documents, de tests ou de simulateurs.",
    "Su hardware reale, al banco, si è visto solo ciò che indica lo stato qui sopra; tutto il resto proviene da documenti, test o simulatori.",
    "実機（ベンチ）で確認したのは上の現状に書かれた内容だけで、それ以外は文書、テスト、シミュレーターに基づきます。",
    "只有上述状态中写明的内容在测试台的真实硬件上确认过；其余均来自文档、测试或模拟器。",
    "Em hardware real, em bancada, só se viu o que o estado acima indica; o resto vem de documentos, testes ou simuladores.",
]
