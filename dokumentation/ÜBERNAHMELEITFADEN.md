# Organisationsspezifische Übernahme

[English guide](../en/README.md) · [Zum Konzept](../konzept/ki-it-sicherheitskonzept.pdf) · [Zur Nutzerbelehrung](../konzept/anlage-1-nutzerbelehrung.pdf)

## Vom Anwendungsfall zur Entscheidung

**Beispiel Wissenssuche** · Ein Team möchte Fragen zu freigegebenen Handbüchern stellen. Klären Sie anhand von Kapitel 4, ob die Verarbeitung vollständig intern bleibt oder ob Auszüge an einen Anbieter gehen. Im zweiten Fall prüfen Sie zusätzlich die Freigabe nach KI-EXT-001.

| Schritt | Entscheidung im Beispiel | Fundstelle |
|---|---|---|
| Auswahl | Welche Handbücher sind aktuell und für diesen Zweck freigegeben? | KI-RAG-001 |
| Zugriff | Welche Abschnitte darf die anfragende Person sehen? Was passiert nach Rechteentzug? | R-03, KI-RAG-002 |
| Löschung | Was geschieht mit Suchvektoren, Zwischenspeichern und Sicherungen? | KI-RAG-003 |
| Übernahme | Wer prüft die Antwort anhand der angegebenen Textstellen? | KI-OUT-001 |

Halten Sie die Entscheidung und das verbleibende Risiko im bestehenden internen Verfahren fest. Für eine andere Funktion wählen Sie über den [Inhaltsindex](INHALTSINDEX.md) die zugehörigen Kennungen.

## Anlage 1 ausfüllen

Öffnen Sie die leere PDF-Datei in einer Anwendung mit Unterstützung für digitale Signaturen. Tragen Sie nach der Belehrung Name, Organisationseinheit, Ort und Datum ein. Prüfen Sie die Angaben vor dem Signieren. Das Signaturfeld sperrt bei unterstützter Signatur alle Felder. Bewahren Sie das ausgefüllte Exemplar ausschließlich intern auf.

## Schutzgrenze

Die öffentliche Referenz bleibt frei von Betriebs- und Organisationsdaten. Anpassungen erfolgen ausschließlich in einer getrennten geschützten Fassung. Dort werden Dokumentstatus, Schutzkennzeichnung, Ablage und Empfängerkreis durch die befugten Stellen festgelegt. Der öffentliche Generator akzeptiert absichtlich nur den öffentlichen Referenzstatus. Eine betriebliche Ableitung benötigt eine dazu passende eigene Kennzeichnungsprüfung.

## Fachliche Übernahme

1. Das zutreffende Szenario und seinen Verarbeitungsumfang bestimmen. Air-Gap und Cloud werden nicht stillschweigend vermischt.
2. Die gemeinsamen KI-Kontrollen auf die vorhandenen Funktionen beziehen. Das bestehende Informationssicherheitskonzept bleibt für allgemeine Infrastruktur, Betrieb und Datenübernahme maßgeblich.
3. Bei Cloud-Inferenz zusätzlich KI-EXT-001 auf den tatsächlich zugelassenen Anbieter, die Datenarten und die Verarbeitungsbedingungen beziehen. Allgemeine Anbieter- und Datenschutzverfahren bleiben bestehen.
4. Die neun Risiken mit tatsächlichen Schutzgrenzen, Schadensfolgen und wirksamen Maßnahmen bewerten. Referenzwerte und eine fremde betriebliche Risikoakzeptanz werden nicht ungeprüft übernommen.
5. Die Nutzerbelehrung auf den freigegebenen Umfang abstimmen. Die Unterschrift bestätigt die tatsächlich erfolgte Belehrung. Eine Belehrung vor einer früheren Nutzung wird nicht unterstellt.
6. Konzept und Katalog in den bestehenden Zuständigkeiten fachlich prüfen und freigeben. Laufende Prüfungen, Änderungen und Vorfälle folgen den bestehenden Verfahren.

Das Konzept führt Festlegungen und deren Anwendung. Zusätzliche Nachweisregister oder Prüfziellisten werden nicht angelegt. Bestehende gesetzliche, vertragliche und betriebliche Pflichten bleiben davon unberührt.

## Austauschbare Technik

Produkte, Modellversionen, Hardwaremengen und Kapazitäten stehen in der vorhandenen Softwareliste und den Dienstkonfigurationen. Das Konzept legt KI-Funktionen, Datenverwendung und Berechtigungsgrenzen fest. Ein technischer Austausch bei unveränderten Festlegungen erfordert keine vollständige Neufassung. Änderungen an Zweck, Datenumfang, Grenzen oder Risiken folgen KI-VAL-002.

## Szenariogrenzen

Air-Gap umfasst keine externe Netzwerkverbindung. Die Dateiübernahme folgt dem bestehenden Verfahren. Cloud umfasst die freigegebene Modellverarbeitung mit internem Dokumentbestand, interner Aufbereitung und intern durchgesetzten Quellrechten. Anbieterbetriebene Werkzeuge, externe Dokumentaufbereitung und Verschlusssachenverarbeitung gehören nicht zum Cloud-Referenzszenario.

Der Trainingsausschluss bezieht sich auf die betriebliche Nutzung und auf die Verwendung ihrer Inhalte durch den Anbieter. Änderungen an dessen Basismodellen bleiben als Anbieteränderungen zu bewerten. Ein alter Cloud-Modellstand wird nicht als jederzeit wiederherstellbar vorausgesetzt.

## Dokumentpflege

Normative Änderungen erfolgen im OSCAL-Katalog. Kontroll- und Quellenkennungen bleiben stabil. Der [Inhaltsindex](INHALTSINDEX.md) führt zur aktuellen Zuordnung. Historische Praxisprüfungen dokumentieren frühere Entscheidungen und ersetzen keine aktuelle Prüfung.

PlantUML-Quellen, SVG, PNG und Diagrammmanifest werden gemeinsam gepflegt. Nach Diagrammänderungen werden zuerst die Abbildungen, dann die DOCX-Dateien und daraus die PDF-Dateien erzeugt. Die Befehle stehen in der [Prüfanleitung](CI_CD.md), die Gestaltung in den [Layoutregeln](LAYOUTREGELN.md). Jede Seite und die Formularfelder der Belehrung werden vor der Freigabe geprüft.
