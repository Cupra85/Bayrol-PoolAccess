<img src="docs/logo-bayrol.png" alt="BAYROL" width="500">

# Bayrol PoolAccess für Home Assistant

*Inoffizielle Integration, kein Produkt von BAYROL.*

Home-Assistant-Integration für BAYROL-Poolsteuerungen, die mit dem Portal
PoolAccess verbunden sind.

> Diese Seite beschreibt den Stand **0.5.2-beta.3**. Die stabile Version ist **0.5.1**.

## Unterstützte Geräte

| Modell | Firmwarestand der Tabelle | Datenpunkte |
|---|---|---|
| Automatic SALT / Cl-pH, mit Smart-&-Easy-Box | v2.50 (260203-0001) | 676 |
| PoolManager: PM5, PRO, Analyt 2, Analyt 3 | v9.2.0 (260404) | 2736 |

### Verfügbarkeit und Teststand

| Modell | Stabil (0.5.1) | Beta (0.5.2-beta.3) | An echter Hardware geprüft |
|---|---|---|---|
| Automatic SALT | ja | ja | Schreibformat mit einem Zahlenwert und einem Schaltwert |
| Automatic Cl-pH | ja | ja | keine Angabe |
| PoolManager 5 | ja | ja | siehe Hinweis |
| PoolManager PRO | – | ja | siehe Hinweis |
| Analyt 2, Analyt 3 | – | ja | nein |

Hinweis: Lesen und Schreiben der Datenpunkte wurde an einem Gerät der PoolManager-Reihe
geprüft. Alle vier Modelle verwenden dieselbe Datenpunkttabelle. Die Beta erscheint in HACS
nur, wenn Vorabversionen aktiviert sind.

Die **PoolManager**-Geräte (PM5, PRO, Analyt 2, Analyt 3) laufen auf derselben Firmware und
teilen sich denselben [Datenpunkt-Katalog](docs/datenpunkte-poolmanager.md); sie verhalten sich
in der Integration identisch.

Die Zahl nennt alle bekannten Datenpunkte, beim Automatic einschließlich drei zusammengefasster
Entitäten (Meldungen, Neue Meldung, Filterpumpe Betriebsart). Beim Automatic werden alle sofort angelegt, beim
PoolManager die Standard-Entitäten und was das Gerät darüber hinaus beantwortet. Welche davon aktiv sind, steht unter
[Aktive Entitäten](#aktive-entitäten); alle anderen lassen sich einzeln einschalten. Der Pool Relax 3 wird nicht unterstützt.

## Installation

Benötigt Home Assistant 2025.1 oder neuer.

**HACS:** Dreipunktmenü → *Benutzerdefinierte Repositories* →
`https://github.com/Cupra85/bayrol-poolaccess`, Kategorie *Integration*. Danach
installieren und Home Assistant neu starten. HACS braucht ein öffentliches Repository.

**Von Hand:** `custom_components/bayrol_poolaccess` nach `config/custom_components/`
kopieren und neu starten.

## Einrichtung

*Einstellungen → Geräte & Dienste → Integration hinzufügen → Bayrol PoolAccess*

- **App-Link-Code** aus PoolAccess, Form `A-aBcDeF`
- **Modell**: Automatic SALT, Automatic Cl-pH oder PoolManager 5; ab 0.5.2-beta.1 auch
  PoolManager PRO, Analyt 2 und Analyt 3
- **Smart-&-Easy-Box**: mit oder ohne, wird nur beim Automatic gefragt

Danach sind die Standard-Entitäten sofort da und füllen sich innerhalb weniger
Sekunden mit Werten.

Modell und Box lassen sich später über das Dreipunktmenü des Eintrags unter *Neu
konfigurieren* ändern. Dabei werden alle Entitäten auf die Voreinstellung zurückgesetzt.

## Optionen

| Option | Voreinstellung | Wirkung |
|---|---|---|
| Schreibzugriff erlauben | an | Werte lassen sich ändern |
| Weitere Datenpunkte anlegen | an | Automatic: legt alle übrigen Datenpunkte deaktiviert an. PoolManager: fragt einmalig mehrere hundert Datenpunkte ab (mehrere Geräte nacheinander) und legt an, was das Gerät beantwortet |
| Herstellererklärung als Attribut | an | Text aus der Firmware im Attribut `beschreibung` |
| Datenpunkte neu ermitteln | – | wiederholt die Erstabfrage, nur PoolManager |

## Entitäten

Die IDs hängen nicht von der Sprache ab: `sensor.bayrol_<seriennummer>_<name>`,
zum Beispiel `sensor.bayrol_26ase2_00000_redox`.

**Automatic**

| Entität | SALT | Cl-pH |
|---|---|---|
| `binary_sensor` `device_online`, `flow_contact` | ja | ja |
| `binary_sensor` `flow_in_230v` | – | ja |
| `sensor` `ph`, `redox`, `temperature`, `ph_dosing_rate`, `ph_minus_canister_status` | ja | ja |
| `sensor` `salt`, `electrolyzer_production_rate` | ja | – |
| `sensor` `cl_dosing_rate`, `cl_canister_status` | – | ja |
| `sensor` `messages`, `event` `message` | ja | ja |
| `number` `ph_target`, `ph_alert_min`, `ph_alert_max` | ja | ja |
| `number` `redox_target`, `redox_alert_min`, `redox_alert_max` | ja | ja |
| `number` `salt_preferred_level` | ja | – |
| `switch` `ph_dosing_on_off` | ja | ja |
| `switch` `salt_electrolysis_on_off` | ja | – |
| `switch` `cl_dosing_on_off` | – | ja |
| `select` `filtration_mode`, `out_1_mode` bis `out_4_mode` | ja | ja |

### Aktive Entitäten

Beim Automatic richtet sich die Auswahl nach Modell und Smart-&-Easy-Box. Alles, was hier
nicht steht, wird deaktiviert angelegt und lässt sich einzeln einschalten, auch die
Datenpunkte des jeweils anderen Modells. Beantwortet das Gerät einen Datenpunkt nicht,
bleibt die Entität nach dem Einschalten *nicht verfügbar*.

| Bereich | SALT und Cl-pH | nur SALT | nur Cl-pH | mit Smart-&-Easy-Box |
|---|---|---|---|---|
| Steuerelemente | Signalton, pH- und Redox-Sollwert, Alarmgrenzen, pH Dosierung | Salzelektrolyse, Boost Mode, bevorzugter Salzgehalt | Chlor Dosierung | Betriebsart Filterpumpe und Ausgang 1 bis 4 |
| Sensoren | Meldungen, Alles in Ordnung, Softwareversion, Paddelschalter, Temperatur, pH, Redox, pH Dosierleistung, pH-Minus Kanister, WLAN Status | Salzgehalt, Betriebsstunden Zelle, Elektrolyse Produktionsleistung | Chlor Dosierleistung, Chlor Kanister | Schaltzustand Ausgang 1 bis 4 |
| Ereignisse | Neue Meldung | | | |
| Diagnose | Gerät online | | | |

Ein Update schaltet neu hinzugekommene Entitäten dieser Liste ein, sofern sie nicht selbst
deaktiviert wurden. Andere bereits aktive Entitäten bleiben aktiv, bis *Neu konfigurieren*
sie zurücksetzt.

Boost Mode (`5.104`) ist an einer echten Anlage noch nicht geprüft.

### Bereiche

| Bereich | Inhalt beim Automatic |
|---|---|
| Steuerelemente | Einstellwerte der Anlage |
| Sensoren | Anzeigewerte und Meldungen |
| Konfiguration | systeminterne Schreibbefehle |
| Diagnose | systeminterne Werte, nur lesbar |

**Achtung:** Unter Konfiguration stehen auch Werks- und Testbefehle, etwa Pumpentest,
Messwert-Simulation, Gerätetyp und WLAN aus. Sie sind ab Werk deaktiviert und an einer
echten Anlage nicht erprobt. Nur einschalten, wer die Wirkung kennt.

### PoolManager (PM5, PRO, Analyt 2, Analyt 3)

Diese Geräte laufen auf derselben Firmware und nutzen denselben Datenpunkt-Katalog; die Modelle
verhalten sich in der Integration identisch. Sie schicken von sich aus nur **473** ihrer Werte
an das Portal: 48 Zahlen, 222 Auswahl- und Statuswerte, 132 Uhrzeiten, 14 Namen und 57 Alarme.
Alle übrigen Werte liefert MQTT nicht.

Die Bereiche richten sich nach den Benutzerebenen der Anlage, die Grenze verläuft zwischen
**Kunde** und **Service**:

| Bereich | Inhalt |
|---|---|
| Steuerelemente | Einstellwerte für Gast und Kunde, darunter Zeitschaltuhren und Namen |
| Sensoren | Anzeigewerte und Alarme |
| Diagnose | Systemzustände, etwa welche Ausstattung vorhanden ist |
| Konfiguration | Einstellungen ab Serviceebene (Funktion der Temperatursensoren, Heizungs-Temperatureingang) |

Ab Werk aktiv sind nur die unten genannten Entitäten. Alle übrigen Werte, die das Gerät
beantwortet, werden deaktiviert angelegt und lassen sich einzeln einschalten.

- Uhrzeiten sind `time`-Entitäten, Namen `text`-Entitäten (höchstens 24 Byte).
- Wochentage sind ein Textfeld, zum Beispiel `Mo, Mi, Fr`. Leer bedeutet keinen Tag.
- Beim Update von 0.4.x fragt die Integration die Datenpunkte einmal neu ab.
- Durch den Plattformwechsel (Sensor zu `time` oder `text`) können dabei Automationen auf alte
  Entitäts-IDs ins Leere zeigen.
- Die Versionen 0.5.0 bis 0.5.2-beta.1 schalteten deutlich mehr Werte ein. Das Update auf
  0.5.2-beta.2 oder neuer deaktiviert sie einmalig, auch selbst eingeschaltete.
- Seit 0.5.2-beta.3 sind Sollwerte und Alarmgrenzen für pH und Chlor `number` statt `select`.
  In Dashboards und Automationen wird aus `select.…_ph_target` dann `number.…_ph_target` und
  aus der Aktion `select.select_option` wird `number.set_value`.

Die Standard-Entitäten sind immer aktiv: `ph`, `cl`, `water_temperature`, `ph_pump_status`,
`cl_pump_status`, `ph_canister_level`, `cl_canister_level`, `filter_pump_current_speed`,
`device_online`, die Zahlen `ph_target`, `ph_alert_min`, `ph_alert_max`,
`setpoint_chlorine`, `lower_alarm_threshold_chlorine`, `upper_alarm_threshold_chlorine`
und die Auswahlen `ph_mode`, `cl_mode`, `filter_pump_mode`.

Dazu kommen die Gegenstücke zur Automatic, sofern die Anlage sie hat: Redox mit Sollwert,
Alarmgrenzen, Betriebsart und Status, aktives Chlor, Salzgehalt, pH- und Chlor-Status,
Betriebsart und Schaltzustand der Ausgänge 1–4, Durchflussalarm und Anzahl aktiver Alarme.

Die übrigen, deaktivierten Entitäten legt die Erstabfrage an. Sie beginnt zwei Minuten nach
dem Start, dauert einige Minuten und läuft bei mehreren Geräten nacheinander.

Die Zustandstexte der Standard-Entitäten sind fest (`On`, `Off`, `Auto`, `Empty` …),
damit Automationen in jeder Sprache gleich bleiben. Meldungstexte und Namen folgen
der Sprache von Home Assistant.

## Sprachen

Deutsch, Englisch, Französisch, Spanisch, Italienisch und Polnisch, sonst Englisch.

- Die meisten Namen stammen aus der Gerätefirmware.
- Rund 270 Namen fehlen dort oder sind unbrauchbar. Sie sind aus dem internen
  Bezeichner gebildet und in [`docs/`](docs/) als `abgeleitet` gekennzeichnet.
- Kommt ein Name mehrfach vor, ist ein Zusatz angehängt, etwa *(Ausgang 1, T1)*.
- Die Automatic-Firmware enthält keine englischen Namen. Diese sind übersetzt.

## Schreibzugriff

In der Voreinstellung eingeschaltet. Änderungen wirken sofort auf die Dosierung einer
echten Anlage. Wer nur anzeigen möchte, schaltet ihn in den Optionen ab.

Ein geänderter Wert erscheint sofort. Bleibt die Bestätigung 90 Sekunden aus, zeigt die
Integration wieder den vorherigen Wert und schreibt eine Warnung ins Protokoll.

## Technik

| Thema | Nutzlast | Bedeutung |
|---|---|---|
| `d02/<serial>/v/<id>` | `{"t":"4.2","v":72,"min":62,"max":82}` | Wert vom Gerät |
| `d02/<serial>/g/<id>` | leer | Wert anfordern |
| `d02/<serial>/s/<id>` | `{"t":"4.2","v":72}` | Wert setzen (PoolManager-Uhrzeit: `h`, `min`, `use_seconds`, ggf. `s`) |
| `d02/<serial>/v/14` | `{"t":14,"id":"4.2","old":"72","new":"73"}` | Änderung am Automatic |

Auswahlwerte sind Textcodes: `"19.106"` beim Automatic, `7408` beim PoolManager.
Die Verbindung läuft über `wss://www.bayrol-poolaccess.de:8083` mit geprüftem
Zertifikat.

**Sperren:** Das Portal kann Zugriffe sperren. Die Integration drosselt Anfragen,
wartet zwischen Verbindungsversuchen 10 bis 600 Sekunden und hört nach abgewiesenen
Anmeldungen auf. Ein Restrisiko bleibt.

## Herkunft der Daten

Datenpunkte, Grenzen und Texte wurden aus Firmwaredateien des Herstellers gelesen.

## Haftungsausschluss

Kein Produkt von BAYROL und von BAYROL weder unterstützt noch geprüft. Marken, Logo
und Firmwaretexte gehören ihren Inhabern. Nutzung auf eigene Verantwortung.

Lizenz des Programmcodes: MIT, siehe [LICENSE](LICENSE).
