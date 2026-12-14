# Prüfstand · Verification record · 1.0.0

**14.12.2026 · ÖFFENTLICH – organisationsneutrale Referenzvorlage**

| Prüfung / Check | Deutsch | English |
|---|---|---|
| Word → PDF | 38 Seiten Konzept, 1 Seite Anlage | 35 concept pages, 1 annex page |
| Diagramme / Diagrams | 8 PlantUML-Quellen mit SVG und PNG | 8 PlantUML sources with SVG and PNG |
| OSCAL 1.1.3 | 34 Kontrollen, 22 Gruppen | 34 controls, 22 groups |
| KI-GOV-003 | 9 Risiken mit je 2 Bewertungen | 9 risks with 2 assessments each |
| Nutzerbelehrung / Briefing | 3 Textfelder und 1 Signaturfeld | 3 text fields and 1 signature field |

## Prüfumfang

Beide DOCX-Paare wurden über den Generator erstellt und mit Word unter Windows einschließlich der Felder gespeichert. Alle Seiten der Word-Exporte wurden gerendert und visuell auf Umbrüche, Tabellen, Abbildungen und Seitenführung geprüft. Die Formulare sind leer. Eine persönliche Signatur wurde nicht ausgeführt.

Die [lokalen Prüfungen](CI_CD.md) umfassen die Projektvalidierung und 44 Tests einschließlich Negativfällen. Die Sprachprüfung vergleicht Kennungen, Szenarien, beide Risikobewertungen, Kontrollzuordnungen und Quellenverknüpfungen. Die englische Übersetzung übernimmt die Quellentitel in der Originalsprache. Die fachlichen Festlegungen und Bewertungen des deutschen Katalogs entsprechen 0.4.0.

## Quellen und Grenzen

Die Erreichbarkeitsprüfung umfasste 41 öffentliche Einträge. 26 Wiedervorlagen vom 01.12.2026 wurden auf Verfügbarkeit und Zuordnung geprüft. Die ursprünglichen Inhaltsprüfdaten bleiben erhalten, soweit keine neue Inhaltsprüfung erfolgte. Die nächste Wiedervorlage ist ein Prüfhinweis bei Wiederverwendung. Während der Pause gibt es keinen laufenden Prüfdienst.

- Q-OPENWEBUI-002 verweist nach HTTP 404 auf [Users & Auth](https://docs.openwebui.com/reference/api/users). Die Zuordnung zu KI-API-001 bleibt bestehen.
- Bei Q-BMI-001 antwortete der ursprüngliche Server mit HTTP 400. Die [Publikationsseite der Bundesregierung](https://www.publikationen-bundesregierung.de/pp-de/publikationssuche/ki-bundesverwaltung-2339310) und eine [PDF-Fassung beim BMDS](https://bmds.bund.de/fileadmin/BMDS/Dokumente/CDR_Leitlinien-ki-bundesverwaltung.pdf) waren erreichbar. Die BMDS-Datei ist binär verschieden und ersetzt den registrierten Stand nicht.
- Die acht ISO-Seiten beschränkten den automatisierten Direktabruf. Ausschließlich öffentliche Kennungen und Metadaten dienen der Orientierung. Eine Normprüfung fand nicht statt.
- Die lokalen Original-PDFs waren im Checkout nicht vorhanden. Der Abgleich mit den registrierten Online-Prüfsummen gelang für Q-BSI-001, Q-BSI-2002-001, Q-BSI-2003-001 und Q-BMVG-001. Für die Behördenquellen wurde bei Zertifikatsproblemen ergänzend der Windows-Vertrauensspeicher verwendet.

## Scope and limitations

Word updated the fields before PDF export. All pages were rendered and visually reviewed. Local checks cover the project validator and 44 tests, including negative cases and comparison of IDs, scenarios, risk ratings, mappings and source links. No personal signature was applied. Original publication titles are retained.

The review covered 41 references and 26 due entries. The Open WebUI link was updated. Eight ISO pages restricted direct automated access. Four registered official PDF hashes were verified. The original BMI server returned HTTP 400 and the alternative government PDF differs at the binary level. The original local inputs were unavailable. Review dates remain historical unless the content was rechecked. No ongoing monitoring, independent translation certification, compliance audit or operational approval is implied.
