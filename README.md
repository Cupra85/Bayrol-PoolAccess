# Bayrol PoolAccess für Home Assistant

Home-Assistant-Integration für BAYROL-Poolsteuerungen, die mit dem Portal
PoolAccess verbunden sind.

> **Teststand 0.2.0.** Geladen und durchgespielt in Home Assistant 2026.2 gegen ein
> **simuliertes** Gerät. Am echten Portal ist diese Fassung noch nicht erprobt.

## Unterstützte Geräte

| Modell | Firmwarestand der Tabelle | Datenpunkte |
|---|---|---|
| Automatic SALT / Cl-pH, mit Smart-&-Easy-Box | v2.50 (260203-0001) | 673 |
| PoolManager 5 | v9.2.0 (260404) | 2736 |

Wie viele Entitäten entstehen, hängt vom Gerät ab: Angelegt wird nur, was es
tatsächlich sendet. Der Pool Relax 3 wird nicht unterstützt.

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
- **Modell**: Automatic SALT, Automatic Cl-pH oder PoolManager 5

Beim ersten Start fragt die Integration die Datenpunkte einmal im Hintergrund ab,
mit zwei Anfragen je Sekunde. Das dauert etwa vier bis fünf Minuten. Entitäten
erscheinen nach und nach, sobald das Gerät antwortet. Danach werden nur noch die
erkannten Datenpunkte abgefragt.

## Optionen

| Option | Voreinstellung | Wirkung |
|---|---|---|
| Schreibzugriff erlauben | aus | Werte lassen sich ändern |
| Alle Datenpunkte anlegen | aus | legt auch nicht gesendete an, deaktiviert |
| Herstellererklärung als Attribut | an | Text aus der Firmware im Attribut `beschreibung` |
| Datenpunkte neu ermitteln | – | wiederholt die Erstabfrage |

## Entitäten

Die IDs hängen nicht von der Sprache ab: `sensor.bayrol_<seriennummer>_<schlüssel>`,
zum Beispiel `sensor.bayrol_26ase2_00000_redox`.

Meldungen des Automatic: *Aktuelle Meldung* als Klartext, *Anzahl aktiver Meldungen*
mit allen Texten als Attribut und je Meldung ein Binärsensor. Der PoolManager
sendet eigene Themen je Alarm.

Beim Automatic sind die Auswahlmöglichkeiten nur für 15 Felder bekannt. Diese sind
Auswahl-Entitäten, die übrigen Felder zeigen ihren Wert als Text an.

## Sprachen

Deutsch, Englisch, Französisch, Spanisch, Italienisch und Polnisch, sonst Englisch.

- Die meisten Namen stammen aus der Gerätefirmware.
- 270 Namen fehlen dort oder sind unbrauchbar. Sie sind aus dem internen Bezeichner
  gebildet und in [`docs/`](docs/) als `abgeleitet` gekennzeichnet.
- Kommt ein Name mehrfach vor, ist ein Zusatz angehängt, etwa *(Ausgang 1, T1)*.
- Die Automatic-Firmware enthält keine englischen Namen. Ein Teil stammt aus der
  Community-Integration, der Rest erscheint auf Englisch noch **auf Deutsch**.

## Schreibzugriff

In der Voreinstellung abgeschaltet. Das Format stammt aus der Community-Integration
und ist hier nicht an einem echten Gerät geprüft. Wer es einschaltet, verändert die
Dosierung einer echten Anlage.

## Technik

| Thema | Nutzlast | Bedeutung |
|---|---|---|
| `d02/<serial>/v/<id>` | `{"t":"4.2","v":72,"min":62,"max":82}` | Wert vom Gerät |
| `d02/<serial>/g/<id>` | leer | Wert anfordern |
| `d02/<serial>/s/<id>` | `{"t":"4.2","v":72}` | Wert setzen |

Auswahlwerte sind Textcodes: `"19.106"` beim Automatic, `7408` beim PoolManager.
Die Verbindung läuft über `wss://www.bayrol-poolaccess.de:8083` mit geprüftem
Zertifikat.

**Sperren:** Von Nutzern sind IP-Sperren durch das Portal berichtet. Ein Restrisiko
bleibt. Die Integration drosselt Anfragen, wartet zwischen Verbindungsversuchen 10 bis
600 Sekunden und hört nach abgewiesenen Anmeldungen auf.

## Quellen

Datenpunkte, Grenzen und Texte wurden aus Firmwaredateien des Herstellers gelesen.
Verbindungsdaten, Schreibformat, Auswahllisten und ein Teil der englischen Texte des
Automatic stammen aus
[0xQuantumHome/bayrol-home-hassistant](https://github.com/0xQuantumHome/bayrol-home-hassistant)
und [RiccardoDalFiume/bayrol-ha-rdf](https://github.com/RiccardoDalFiume/bayrol-ha-rdf),
siehe [NOTICE](NOTICE).

## Haftungsausschluss

Kein Produkt von BAYROL und von BAYROL weder unterstützt noch geprüft. Marken, Logo
und Firmwaretexte gehören ihren Inhabern. Nutzung auf eigene Verantwortung.

Lizenz des Programmcodes: MIT, siehe [LICENSE](LICENSE).
