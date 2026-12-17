---
tags: [uek313, anforderungen, kundengespräch, erhebungsbogen]
datum: 03.12.2026
quelle: ÜK 313 Tag 2, Kundengespräch mit Erhebungsbogen
---

# Kundenanforderungen klären

**Was muss man alles wissen, bevor man ein Netzwerk aufbauen kann?**

```mermaid
flowchart LR
    A["Erhebungsbogen<br/>vorbereiten"] --> B["Kundengespräch<br/>+ Room Tour"] --> C["Zusammenfassen<br/>& bestätigen"] --> D["Nachbearbeitung<br/>Mail mit offenen Fragen"] --> E["Netzwerk-<br/>vorschlag"]
```

## Fragen gruppieren
Die klassischen Fragen stellt man lieber **gebündelt und gruppiert**:

| Bereich | Was man wissen muss |
|---|---|
| **Grösse** | Anzahl Mitarbeitende und Geräte, WLAN oder LAN, zukünftige Erweiterungen |
| **Dienste** | Welche Geräte (Drucker, Notebook, PC, Server), WLAN ja/nein, Gebrauch (Video, normales Office, Datenbank …) |
| **Sicherheit** | Gäste-WLAN, Firewall, Backup |
| **Budget** | Wie viel darf es kosten? |

## Tipps fürs Gespräch
- **Fachbegriffe vermeiden.** «Wollen Sie einen Access Point?» versteht der Kunde wahrscheinlich nicht. Besser fragen: **«Wo im Gebäude brauchen Sie Internet?»**
- Auch **«Bandbreite»** eher vermeiden. Lieber fragen, **wofür** sie das Internet brauchen (z. B. Videocalls).
- **Hat es dort Strom?** Wichtig für Access Points und Geräte.
- **Berechtigungen und Datenschutz** sind am Anfang weniger wichtig. Das wird erst bei der Konfiguration wichtig, weil wir jetzt noch keine Benutzerdaten haben. Man kann es auch im Nachhinein noch beantworten.
- Will der Kunde **maximale Sicherheit**, holt man eine **eigene Firewall**: Der Verkehr aus dem Internet geht dann zuerst durch die Firewall und erst danach zum Router bzw. ins LAN.
- Weiss der Kunde **nicht, wie viel Budget** er hat: zuerst die Daten holen, dann einen **Kostenvorschlag** machen.

Aus den Antworten des Kunden kann man viel besser einschätzen und planen: wie viele Switches, Router und APs, welche Art von Hardware, welche Geschwindigkeit, Einrichtung, Konfiguration und am Schluss die Finalisierung der Hardware.

## Erhebungsbogen
Man erstellt für den Kunden einen **Erhebungsbogen** mit vorgegebenen Bereichen, damit **nichts vergessen** wird:
- Teilnehmende und Geräte · Räume und Standort · Dienste
- Bandbreite · Sicherheit · WLAN
- Budget und Terminierung · Betrieb und Ansprechperson
- Erweiterung · Überwachung

> [!important] Muss oder Nice-to-have?
> Mit dem Kunden zusammen anschauen, **was ein Muss ist und was nice to have**.
> Beispiel Geschwindigkeit: Es **muss** für Videocalls reichen, **nice to have** wäre 10 Gbit/s.

## Beispiel aus dem ÜK
**Angaben des Kunden:**
- Gäste brauchen WLAN
- 2 Netzwerkdrucker
- Wachstum auf 20 Mitarbeitende
- Budget 3000 Fr.
- Genug Durchsatz für Videocalls
- 4 PCs am LAN angeschlossen

**Unser Vorschlag (kundenfreundlich formuliert):**
- **1 Router mit Firewall:** schützt das Netzwerk vor Angriffen aus dem Internet.
- **1 Switch mit 48 Anschlüssen:** für die 4 PCs und die 2 Drucker. Es bleibt genug Platz für neue Arbeitsplätze, wenn die Firma auf 20 Mitarbeitende wächst.
- **2 WLAN-Sender (Access Points):** guter Empfang im ganzen Büro, mit zwei getrennten WLANs:
  - **Firmen-WLAN** für die Mitarbeitenden
  - **Gäste-WLAN:** Gäste haben nur Internet und sehen die Firmengeräte und Daten nicht
- **Videocalls:** Die Geräte geben Videocalls Vorrang (QoS), damit Bild und Ton nicht ruckeln.
- Vom Switch zum Router **10 Gbit/s**, vom Switch zu den PCs **1 Gbit/s**.

| Kosten | Betrag |
|---|---|
| Geräte | ca. 1300 Fr. |
| Installation und Einrichtung | ca. 1200 Fr. |
| Reserve | ca. 500 Fr. |
| **Total** | **3000 Fr.** |

> [!note] Verbesserungsidee
> Ein **24-Port-Switch** würde wahrscheinlich auch reichen (20 Arbeitsplätze + 2 Drucker + 2 APs = 24) und wäre günstiger. 48 Ports geben dafür sehr viel Reserve.
> Die **10 Gbit/s** zum Router bringen nur etwas, wenn auch der Internetanschluss so schnell ist. Sonst reicht 1 Gbit/s.

## Reflexion Kundengespräch
- **Offene Punkte** schriftlich und verständlich nachfragen.
- Am Anfang nochmals kurz erwähnen, **worum es eigentlich geht** und was das Thema ist.
- Ein paar Fragen haben sich wiederholt.
- Ein paar Fragen konnte der Kunde nicht beantworten, weil er das als Laie gar nicht wissen kann. Lieber **zusammen anschauen** und sich direkt zeigen lassen, z. B. mit einer **Room Tour**.
- Am Schluss **zusammenfassen**, was die nächsten Schritte sind, und überprüfen, ob alles richtig aufgeschrieben und verstanden wurde. So gibt es keine Komplikationen.
- Danach eine **Mail**, die alles nochmals zusammenfasst, damit der Kunde weiss, was läuft.
- Es waren viele Fragen. Gut war, dass wir zwischendurch gesagt haben, **wie weit wir sind**, damit der Kunde nicht unruhig wird.

## Nachbearbeitung
Jetzt kommt die Nachbearbeitung: Können wir mit den Infos ein Netzwerk aufbauen? Wenn etwas fehlt, schreiben wir eine **höfliche Mail**, die nach den fehlenden Infos fragt.

## Siehe auch
- [[Anforderungen & Netzwerkdienste]]
- [[LAN-Komponenten & Kabel]]
- [[Umsetzungsplan]]
- [[ÜK 313 – Überblick]]
