---
tags: [uek313, betriebsdokumentation, dokumentation, lb2]
datum: 09.12.2026
quelle: ÜK 313 Tag 4, eigene Notizen zusammengeführt mit einer KI-bereinigten Fassung
---

# Betriebsdokumentation

Die Betriebsdokumentation müssen wir für die **LB2** aufbauen. Wie das Projekt dazu abläuft, steht in [[LB2 – Ablauf & Meilensteine]].

## Wozu eine Betriebsdokumentation?
Sie schafft einen **Überblick über das ganze System**. Wenn eine neue IT-Fachperson kommt, schaut sie die Betriebsdokumentation an und weiss danach genau:
- **was** eingerichtet wurde und **wie**,
- welche **Services** auf welchen Geräten laufen,
- was der **aktuelle Stand** ist.

Sie soll das System verstehen, warten und weiterbetreiben können, **ohne die ursprünglichen Ersteller fragen zu müssen**. Darum stehen darin Geräte, Konzepte, Diagramme und eine Inventarliste.

> [!info] Für den ÜK etwas mehr als üblich
> Im ÜK ist auch noch einiges aus dem [[Umsetzungsplan]] mit drin, beides ist kombiniert. **Anforderungskatalog** und **Kundengespräche** gehören normalerweise nicht in eine Betriebsdokumentation. Für den ÜK nehmen wir sie trotzdem auf, damit alles beisammen ist.

## Unser Szenario
Wir sind selbst eine **Firma** und bauen als diese Firma ein **Netzwerk für eine andere Firma**, und zwar im **Serverraum der Noser Young** mit echten Kabeln und Geräten. Die eigene Firma dürfen wir **frei erfinden**: Name, seit wann es sie gibt, ein Logo. Die Einleitung beschreibt das Dokument und stellt die Firma kurz vor.

> [!todo] Auftrag
> Ein **Word-Dokument als Vorlage** erstellen, mit **allen Kapiteln** und **vorbereiteten Tabellen**. Wichtig sind auch ein **Titelblatt** und eine **Einleitung**.

## Die Kapitel
| # | Kapitel | Inhalt |
|---|---|---|
| 1 | **Einleitung & Organisation** | Projektbeschreibung, Zweck der Dokumentation, fiktive eigene Firma und Kunde |
| 2 | **Anforderungskatalog** | Anforderungen des Kunden, **Erhebungsbogen**, Rahmenbedingungen |
| 3 | **Komponentenauswahl** | Verwendete Hardware und Software mit Begründung, Produktvergleiche |
| 4 | **Namensschema** | Einheitliche Namen für Server, Clients, Switches, Access Points |
| 5 | **IP-Konzept** | Subnetze, DHCP-Bereiche, statische IPs, Gateway, DNS |
| 6 | **Netzwerkplan** | Logischer und physischer Plan mit **Legende** und **Infobox** |
| 7 | **Patchplan** | Welcher Switchport geht auf welchen Patchpanel-Port und zu welchem Endgerät |
| 8 | **Inventar / Geräteliste** | Geräte, IP- und MAC-Adressen, Gateway, verwendete Services |
| 9 | **Umsetzungs- & Wartungsplan** | Arbeitspakete, Meilensteine, Zeitplan und Wartungsintervalle |
| 10 | **Inbetriebnahme-Protokoll** | Die tatsächliche Konfiguration Schritt für Schritt, mit Screenshots |
| 11 | **Monitoring & Eskalationsmatrix** | PRTG, Sensoren, Grenzwerte, Alarmierung |
| 12 | **Testprotokolle** | Testfälle mit Nummer, erwartetem und tatsächlichem Ergebnis |
| 13 | **Kundengespräche** | Gesprächsprotokolle und Änderungswünsche |

## Die Kapitel im Detail

### 1. Einleitung & Organisation
Titelblatt, Einleitung zum Dokument, kurze Vorstellung der eigenen (fiktiven) Firma und des Kunden.

### 2. Anforderungskatalog
Was der Kunde will, festgehalten mit dem **Erhebungsbogen**. Siehe [[Kundenanforderungen klären]].

### 3. Komponentenauswahl
- Normalerweise macht man einen **Produktvergleich mit 2–3 Produkten**, und das für jede Komponente.
- Ist schon etwas vorhanden (z. B. ein Server), nimmt man es, wenn es **gut genug** ist.
- Der **Entscheid** steht auch hier drin. Er kommt erst **nach dem Entscheid des Kunden**.
- **In der LB2 entscheiden wir selbst.** Darum braucht es keinen erfundenen Kundenentscheid, aber jede Wahl wird **begründet**.

Mehr zu den Geräten: [[LAN-Komponenten & Kabel]].

### 4. Namensschema
Ein Konzept, wie wir alles benennen, damit man am Namen erkennt, was es ist und wo es steht. Gewisse Teile kann man zusammenfassen.

| Gerät | Beispiel |
|---|---|
| Windows-Server/-Client | `WIN-M313-UNTERRICHT-01` |
| Mac | `MAC-M313-UNTERRICHT-01` |

> [!tip] Gutes Namensschema
> Immer gleicher Aufbau (z. B. Typ – Ort/Projekt – Zweck – Nummer), keine Leerzeichen und eine fortlaufende Nummer mit führender Null.

### 5. IP-Konzept
- **Subnetze**
- **DHCP-Scopes** und welche Geräte **statische** Adressen bekommen
- **Gateway** und DNS

Wie man das aufbaut: [[MAC, IP, DHCP & DNS]] und [[Umsetzungsplan#IP-Adressplan und IP-Konzept]].

### 6. Netzwerkplan
**Logisch und physisch**, mit **Infobox** und **Legende**, die schon ausführlich sein sollten. Siehe [[Logischer & physischer Netzwerkplan]].

### 7. Patchplan
Zeigt, **welche Ports mit welchen Ports verbunden** sind, vor allem am Patchpanel, am Switch oder am Router. So kann man jede Verbindung verfolgen.
- Switch- und Patchpanel-Ports sind meistens gleich nummeriert.
- Switches und Server haben wir entweder selbst benannt oder sie hatten schon einen Namen.
- **Wichtig:** Auch das **Endgerät** gehört dazu, damit man weiss, was angeschlossen ist.

| Switch-Port | Patchpanel-Port | Dose | Endgerät |
|---|---|---|---|
| SW01-P01 | PP01-01 | R1-01 | WIN-M313-UNTERRICHT-01 |

### 8. Inventar / Geräteliste
Grobe Übersicht der Geräte und eine Inventarliste mit den verwendeten Services, in einer Tabelle:

| Bezeichnung | Typ | IP-Adresse | MAC-Adresse | Gateway | Services |
|---|---|---|---|---|---|

### 9. Umsetzungs- & Wartungsplan
- **Umsetzung:** wie sie ablaufen soll, mit den **Meilensteinen** und **Arbeitspaketen**, die wir uns gesetzt haben.
- **Wartungsplan** als eigener Unterabschnitt: **wann** was gewartet wird (Intervalle, wiederkehrende Aufgaben).

### 10. Inbetriebnahme-Protokoll
Die ganze Konfiguration der Umsetzung, die **einzelnen Schritte** am besten mit **Screenshots**. Hier zählt, was **wirklich** konfiguriert wurde, nicht eine theoretische Beschreibung.

### 11. Monitoring & Eskalationsmatrix
Unsere Software ist **PRTG** (siehe [[Monitoring mit PRTG]]). Wichtig sind:
- welche **Sensoren** es gibt und wann sie **ausschlagen** (Grenzwerte),
- wann ein **Fehler** ausgelöst wird,
- was dann passiert: **Mail**, **SMS** oder etwas anderes, und wer zuständig ist.

### 12. Testprotokolle
Jeder Test bekommt eine **eindeutige Nummer**:

| Nr. | Testfall | Beschreibung | Erwartetes Ergebnis | Ergebnis | Status |
|---|---|---|---|---|---|
| T01 | Client erhält IP | PC am Netz anschliessen, `ipconfig` | IP aus dem DHCP-Bereich | IP 192.168.10.101 erhalten | OK |

Klappt ein Test nicht, steht beim Ergebnis **warum**.

### 13. Kundengespräche
Protokolle der Kundengespräche, wenn wir in echt eines hätten. Zwischendurch kommt ein **Änderungswunsch** vom Kunden, darauf vorbereitet sein. Er wird nichts Grosses sein, z. B. ein zusätzlicher Access Point.

> [!example] Beispiele aus unserem Aufbau
> Screenshots zu Inbetriebnahme, Testprotokoll und PRTG-Monitoring: [[Praxis – Inbetriebnahme, Tests & PRTG]].

> [!example] Meine fertige LB2
> So sieht die Betriebsdokumentation ausgefüllt aus: [[LB2 – Meine Betriebsdokumentation (Alpine Solutions AG)]].

## Siehe auch
- [[LB2 – Meine Betriebsdokumentation (Alpine Solutions AG)]]
- [[Praxis – Inbetriebnahme, Tests & PRTG]]
- [[LB2 – Ablauf & Meilensteine]]
- [[Umsetzungsplan]]
- [[Monitoring mit PRTG]]
- [[ÜK 313 – Überblick]]
