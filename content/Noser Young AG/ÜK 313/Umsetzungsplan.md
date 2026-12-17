---
tags: [uek313, planung, umsetzungsplan, ip-konzept, netzwerkplan]
datum: 04.12.2026
quelle: ÜK 313 Tag 3, Aufgabenblatt Umsetzungsplan
---

# Umsetzungsplan

Wie setzen wir ein Projekt um? Im Umsetzungsplan planen wir das ganze Projekt so, dass wir es nachher **1:1 in der realen Welt** aufbauen und konfigurieren können.

## Das gehört hinein
- **Netzwerkplan** (physisch und logisch)
- **IP-Adressplan** bzw. IP-Konzept
- **Patchplan** (Dose → Patchpanel-Port → Switch-Port → Gerät)
- **Materialliste**
- **Zeitplan** mit Meilensteinen und Arbeitspaketen
- **Testkriterien** (Abnahme)
- **Risiken und Fallback** (bei grösseren Projekten)

> [!info] Nächste Woche: Betriebsdokumentation
> Die **Betriebsdokumentation** kommt **nach** der Umsetzung. Sie enthält alles, was man braucht, um das Netz danach in Stand zu halten.

## Netzwerkplan
- Jeder Netzwerkplan braucht eine **Legende**, damit klar ist, was was ist und wie es beschriftet ist.
- Beim **logischen** Plan schreibt man **IP, Namen, MAC und Abkürzungen** dazu, damit alles direkt ersichtlich ist.
- In einem **kleinen Infokasten** auf dem Plan stehen: **Subnetz**, **Subnetzmaske**, **Netz-ID**, **Standard-Gateway** und welcher **DNS** verwendet wird.
- Am besten ist alles **auf einer Seite**.
- Hat man z. B. **10 gleiche PCs**, darf man nur **ein Symbol** zeichnen, muss aber klar angeben, dass es **10 PCs** sind, und die **IPs eindeutig zuordnen**.
- Noser Young AG hat **keine vorgegebene Struktur** für Netzwerkpläne.

So sieht unser physischer Netzwerkplan für den Schulungsraum der Seeland Weiterbildung GmbH aus:

![[netzwerkplan-schulungsraum.png]]
*Physischer Netzwerkplan Schulungsraum mit Dosen, Patchpanel, Legende und IP-Infos (erstellt mit KI-Unterstützung)*

Mehr dazu: [[Logischer & physischer Netzwerkplan]]

## IP-Adressplan und IP-Konzept
Der IP-Adressplan enthält **Subnetze**, **DHCP-Scopes** und die **IP-Ranges der statischen Adressen**.

Das **IP-Konzept** beschreibt nur, **wie die Adressen eingeteilt** sind. Fixe IPs gibt es darin noch keine. Die Bereiche werden am Anfang **grob geschätzt**:

| Bereich | Beispiel | Verwendung |
|---|---|---|
| .1 | 192.168.10.1 | Router / Gateway |
| .2 – .59 | statisch | Server, NAS, Switches, Access Points |
| .60 – .99 | statisch | Drucker (eher viel, nur grobe Schätzung) |
| .100 – .199 | **DHCP** | PCs, Notebooks, Handys |
| .200 – .254 | **Reserve** | für später |

> [!tip] So macht es Noser Young
> Bei Noser Young ist das in einem **Excel-Sheet** festgehalten: Auf der **1. Seite** stehen die **Ranges**, auf der **2. Seite** jedes Gerät mit seiner IP. Bekommt ein Gerät die Adresse per DHCP, schreibt man **«DHCP»** statt der IP.

Mehr dazu: [[MAC, IP, DHCP & DNS]], [[IP-Adressierung & Subnetting]]

## Materialliste
| Modell | Art | Anzahl | Preis |
|---|---|---|---|
| z. B. TP-Link TL-SG1024 | Switch 24 Port | 1 | … |

Anhand der Materialliste kann man dem Kunden auch einen **Preisvorschlag** machen, damit er genau sieht, was wie teuer ist. Man kann sie als **Vorlage für eine Offerte** nutzen, natürlich nicht 1:1, weil der Kunde keine Excel-Tabelle möchte. → [[Offerte erstellen]]

## Zeitplan und Meilensteine
Der Zeitplan ist eigentlich selbsterklärend. Man kann ihn in **Wochen, Tage oder Stunden** aufteilen. Wichtig sind die **Meilensteine**: Wenn Phase 1 (Planung) fertig ist, ist der **1. Meilenstein** erreicht. Dann geht es in die Entscheidung bzw. die Umsetzung.

```mermaid
flowchart LR
    P1["Phase 1<br/>Planung"] --> M1(("M1")) --> P2["Phase 2<br/>Umsetzung"] --> M2(("M2")) --> P3["Phase 3<br/>Test & Abnahme"] --> M3(("M3<br/>Abschluss"))
```

> [!important] Abschliessbare Schritte
> Die Schritte bzw. Arbeitspakete sollen alle **abschliessbar** sein. Man muss klar sagen können: Das ist **fertig**.

## Testfälle
- Die **Testkriterien** werden schon **am Anfang** aufgeschrieben. Wenn wir sie am Ende alle getestet haben, ist das Projekt **fertig und abgeschlossen**.
- Zu jedem Testfall schreibt man das **erwartete Ergebnis**.
- Es muss so genau sein, dass **jeder**, der unsere Ziele liest, das Projekt umsetzen und testen kann. Beispiel: «Ich teste von meinem Laptop aus alle IP-Adressen der Geräte und bekomme von jedem Gerät eine Antwort.»

| Nr. | Testfall | Erwartetes Ergebnis |
|---|---|---|
| T01 | PC an Dose D01 einstecken | erhält IP aus dem DHCP-Bereich, Internet geht |
| T02 | Handy im Gäste-WLAN | Internet geht, kein Zugriff auf Server und Drucker |

Mehr dazu: [[Netzwerk testen – Testkonzept & Sicherheit]]

## Risiken
Risiken schreibt man vor allem bei **grösseren Projekten** auf: Was kann schiefgehen? Beispiel: Wir müssen Geräte bestellen, und die Lieferung kommt erst kurz vor knapp. Welche **Auswirkungen** hätte das?
Wenn man das vorher einschätzt, kann man schon **Massnahmen** definieren. So ist man nachher nicht einfach im Stress, wenn nichts mehr funktioniert. Es ist viel besser, wenn alle Fälle schon grob vorgeplant sind und klar ist, was man dann macht (**Fallback** = Plan B).

| Risiko | Auswirkung | Massnahme / Fallback |
|---|---|---|
| Lieferung kommt zu spät | Termin verschiebt sich | früh bestellen, Ersatzgerät bereithalten |
| DHCP-Server fällt aus | Geräte bekommen keine IP | DHCP kurzfristig auf dem Router einschalten |

## Wünsche der Kundin während der Umsetzung
Kundinnen und Kunden haben oft noch **Wünsche während der Umsetzung**. Dafür sollte man Platz einplanen, und wir müssen damit umgehen können:
1. Den Wunsch **aufnehmen**.
2. Die **Auswirkungen** planen: Gibt es mehr Zeitaufwand oder mehr Kosten? Muss der Netzwerkplan angepasst werden? Gibt es ein neues Gerät, das neu geplant werden muss?
3. Eine **Mail** an den Kunden schreiben und es besprechen, damit alles **festgehalten** ist.
4. Die **Änderungen festhalten** und **testen**.

## Siehe auch
- [[Kundenanforderungen klären]]
- [[Monitoring mit PRTG]]
- [[ÜK 313 – Überblick]]
