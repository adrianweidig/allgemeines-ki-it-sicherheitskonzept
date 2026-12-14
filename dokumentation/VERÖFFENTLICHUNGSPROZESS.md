# Veröffentlichungsentscheidung vom 14.12.2026

Der Maintainer hat die zweisprachige Abschlussausgabe beauftragt. Die erste stabile Ausgabe erhält Version 1.0.0 und den Git-Tag `v1.0.0`. Die Versionsnummer gilt gemeinsam für Konzept, Anlage, Kataloge und Register. Sie kennzeichnet den Dokumentstand und keine Freigabe einer konkreten Umgebung.

1. Lokale [Prüfungen](CI_CD.md) durchführen, [Prüfgrenzen](PRÜFPROTOKOLL-1.0.0.md) und Änderungen dokumentieren. Eine unabhängige fachliche Abnahme einer Organisation ist davon getrennt.
2. Der Maintainer oder die beauftragte Person veröffentlicht den geprüften Commit. Das ZIP enthält die zur Nutzung vorgesehenen Dateien beider Sprachen aus Git. GitHub stellt den vollständigen Quellstand separat bereit. SHA-256 sichert den Dateivergleich. Tag und Paket tragen keine gesonderte kryptografische Herausgebersignatur.
3. Tag und Release während der Pflegepause unverändert aufbewahren. Bei einem erheblichen Fehler die betroffene Ausgabe kennzeichnen und gegebenenfalls zurückziehen. Ersatz nur mit neuer Versionsnummer, Änderungsvermerk und neuer Freigabe veröffentlichen.
4. Nach Veröffentlichung die beiden Workflows und die geplanten Dependabot-Updates aus dem Hauptzweig entfernen und Actions deaktivieren. Historie, Sichtbarkeit und Rechte bleiben erhalten. Eine Wiederaufnahme erfordert eine neue Entscheidung.
