---
tags: [uek313, lb2, betriebsdokumentation, projekt]
datum: 11.12.2026
quelle: Eigene Abgabe «LB2_Tim-Bürgin», Version 1.1 vom 11.12.2026 (72 Seiten)
---

# LB2 – Meine Betriebsdokumentation (Alpine Solutions AG)

Meine Abgabe für die **LB2** im ÜK 313: eine komplette Betriebsdokumentation nach dem Aufbau aus [[Betriebsdokumentation]], umgesetzt in den Phasen aus [[LB2 – Ablauf & Meilensteine]].


## Das Projekt
| | |
|---|---|
| **Eigene Firma** | Tims ICT Solutions (fiktiv), Zürich-Altstetten, «gegründet» 2000 |
| **Kundin** | Alpine Solutions AG: neuer Bürobereich, 8 Mitarbeitende, in 2 Jahren 22 |
| **Ziel** | Kleines LAN planen, aufbauen, mit PRTG überwachen und übergeben |
| **Umsetzung** | 09.–11.12.2026 im Serverraum der Noser Young AG |
| **Ergebnis** | Abgenommen, alle Abnahmekriterien AK01–AK05 erfüllt |

**Geplant** wurde das ganze Netz für 22 Arbeitsplätze, **gebaut** im ÜK nur ein Ausschnitt: Router, Switch, Patchpanel, Server, Access Point und ein Laptop als PC01. Diese Trennung von **Soll (Planung)** und **Ist (ÜK)** zieht sich durch die ganze Doku.

## Wichtigste Entscheide
- **Komponenten** mit Produktvergleich (Punkte = Bewertung × Gewicht): Router Ubiquiti Cloud Gateway Ultra, Switch Netgear GS348PP (48 Ports, PoE+), 3 × Access Point Ubiquiti U7 Lite. Material CHF 1572.40, also CHF 72.40 über Budget, für den dritten AP von der Kundin bewilligt.
- **Namensschema:** Gerätetyp + zweistellige Nummer, z. B. `RT01`, `SW01`, `SRV01`, `AP02`, `PC15`. Dosen, Patchpanel-Ports und Kabel haben eigene Kürzel (`D0105`, `PP01-05`, `K012`).
- **IP-Konzept:** Firmennetz 192.168.1.0/24, Gästenetz 192.168.20.0/24 (VLAN 20, nur geplant).

| Bereich | Verwendung | Vergabe |
|---|---|---|
| .1–.19 | Router, Access Points | statisch / Reservation |
| .20–.49 | Server, Drucker | statisch |
| .100–.129 | Arbeitsplätze (PC01 = .101) | DHCP mit Reservation |
| .130–.229 | Laptops und Handys | DHCP |
| .50–.99, .230–.254 | Reserve | frei |

## Änderungswünsche der Kundin
- **Ä01:** unmanaged statt managed Switch. Folge: Der Switch hat keine IP-Adresse und wird von PRTG nicht überwacht.
- **Ä02:** E-Mail an die Kundin bei Internetausfall. Neuer PRTG-Sensor «Internet» (Ping auf 1.1.1.1). Wichtig: Die Mail kommt erst **nach** dem Ausfall an, weil sie über dieselbe Leitung geht.

## Tests
Neun Testfälle T01–T09, alle OK ausser T07 (Gäste-WLAN), der im ÜK ohne VLAN entfällt. Beispiele mit Screenshots: [[Praxis – Inbetriebnahme, Tests & PRTG]].

## Was ich gelernt habe (Befunde)
| Nr. | Befund | Lehre daraus |
|---|---|---|
| B01 | Router-WAN bekam keine Adresse, Laptop nur 169.254.x.x | Vorher abklären, ob der Anschluss DHCP oder eine statische IP braucht |
| B02 | PRTG-Mails wurden im ÜK nicht zugestellt | SMTP-Server eintragen und zusätzlich Push oder SMS einrichten |
| B03 | Ping auf den Server zuerst 100 % Verlust | Die Windows-Firewall blockiert Ping, Regel «Echo Request» freigeben |
| B04 | AP am falschen Netzteil, Auto-Discovery legte unnötige Sensoren an | Strom nach Hersteller-Spezifikation, nur geplante Sensoren behalten |
| B05 | Nach Windows-Updates waren Traffic-Sensoren rot | Nach jedem Update PRTG kontrollieren, im Wartungsplan aufnehmen |
| B06 | Speedtest nur 94 Mbit/s statt 500 | Der ÜK-Router hat nur 100-Mbit-Ports, Gigabit-Router einsetzen |
| B07 | PRTG konnte keinen PDF-Bericht erstellen | Bericht als HTML erzeugen und im Browser als PDF speichern |

> [!tip] Für das nächste Projekt
> **Abweichungen** (A01–A06) und **Befunde** sauber festhalten lohnt sich: Sie zeigen, dass man nicht nur geplant, sondern wirklich gebaut und getestet hat.

## Siehe auch
- [[Betriebsdokumentation]]
- [[LB2 – Ablauf & Meilensteine]]
- [[Praxis – Inbetriebnahme, Tests & PRTG]]
- [[Monitoring mit PRTG]]
