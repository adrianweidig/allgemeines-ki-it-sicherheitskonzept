# Lokale Prüfung und Dokumenterzeugung

Die Pflege ruht seit dem 14.12.2026. Für den Abschluss wurden die Prüfungen lokal ausgeführt. GitHub Actions und die geplanten Dependabot-Updates entfallen nach dem Release.

## Vorhandenen Stand prüfen

Python 3.12 im Repository verwenden. Die letzte Option ermöglicht die Prüfung eines öffentlichen Checkouts ohne die unveröffentlichten Eingangsdateien. Bei vorhandenen Originalen diese Option weglassen. Für die Netzprüfung zusätzlich `--online` angeben. Fälligkeiten werden am Ausführungstag bewertet.

```powershell
python -m pip install -r validierung/anforderungen.txt
python -m unittest discover -s validierung/testfälle -p "test_*.py"
python validierung/validiere_projekt.py --streng --ohne-lokale-eingaben
```

## Bei Änderungen neu erzeugen

Nur für geänderte Diagramme mit Java 17 oder neuer und dem im Skript verifizierten PlantUML ausführen. Für Englisch `--en` ergänzen.

```powershell
python validierung/erzeuge_diagramme.py --werkzeug-herunterladen
```

Im Projektstamm unter Windows mit Microsoft Word ausführen. Das Skript aktualisiert Inhaltsverzeichnis und Seitenfelder und speichert das DOCX vor dem PDF-Export. Nach jedem Schritt bei Fehlern abbrechen. Nur leere Formulare verwenden.

```powershell
python validierung/erzeuge_dokumente.py
powershell -NoProfile -File validierung/aktualisiere_word_felder.ps1
python validierung/erzeuge_dokumente.py --belehrung
powershell -NoProfile -File validierung/aktualisiere_word_felder.ps1 -OhneInhaltsverzeichnis -DocxPfad konzept/anlage-1-nutzerbelehrung.docx -PdfPfad konzept/anlage-1-nutzerbelehrung.pdf
python validierung/erzeuge_dokumente.py --belehrung-formular konzept/anlage-1-nutzerbelehrung.pdf
python validierung/erzeuge_dokumente.py --en
powershell -NoProfile -File validierung/aktualisiere_word_felder.ps1 -DocxPfad en/ai-information-security-concept.docx -PdfPfad en/ai-information-security-concept.pdf
python validierung/erzeuge_dokumente.py --en --belehrung
powershell -NoProfile -File validierung/aktualisiere_word_felder.ps1 -OhneInhaltsverzeichnis -DocxPfad en/annex-1-user-briefing.docx -PdfPfad en/annex-1-user-briefing.pdf
python validierung/erzeuge_dokumente.py --belehrung-formular en/annex-1-user-briefing.pdf
```

Die englischen Texte der gemeinsamen Dokumentvorlage stehen in [document-text.json](../en/document-text.json). Festlegungen, Begründungen und Risiken sind im jeweiligen Katalog hinterlegt. Bei Änderungen beide Sprachstände abgleichen und alle betroffenen Seiten und Formularfelder prüfen.
