> **Stand 14.12.2026 · Die Arbeit an diesem Repository ruht bis auf Weiteres.**
>
> **14 December 2026 · Maintenance is paused until further notice.** [Release v1.0.0](https://github.com/adrianweidig/allgemeines-ki-it-sicherheitskonzept/releases/tag/v1.0.0)

# KI-Informationssicherheitskonzept · AI Security Concept

![Air-Gap und Cloud · 34 Kontrollen · 9 Risiken · Deutsch und Englisch](dokumentation/medien/referenz.svg)

Welche Daten darf ein KI-Assistent lesen, an ein Cloud-Modell senden oder mit Werkzeugen bearbeiten? Diese **öffentliche, organisationsneutrale Referenzvorlage** ergänzt ein bestehendes IT-Sicherheitskonzept für Chat, Wissenssuche (RAG) und KI-Agenten.

**[English guide](en/README.md)** · This reference helps security teams decide what AI assistants may read, send to a cloud model or change with tools. It covers chat, retrieval-augmented generation (RAG) and AI agents.

| | Deutsch | English |
|:--|:--|:--|
| Konzept · Concept | [PDF](konzept/ki-it-sicherheitskonzept.pdf) · [Word](konzept/ki-it-sicherheitskonzept.docx) | [PDF](en/ai-information-security-concept.pdf) · [Word](en/ai-information-security-concept.docx) |
| Nutzerbelehrung · User briefing | [Signierbares PDF](konzept/anlage-1-nutzerbelehrung.pdf) · [Word](konzept/anlage-1-nutzerbelehrung.docx) | [Signable PDF](en/annex-1-user-briefing.pdf) · [Word](en/annex-1-user-briefing.docx) |
| Einstieg · Start here | [Anleitung](dokumentation/ÜBERNAHMELEITFADEN.md) · [Diagramme](diagramme/README.md) | [Guide](en/README.md) · [Diagrams](en/diagrams/README.md) |
| Kontrollen · Controls | [Index](dokumentation/INHALTSINDEX.md) · [OSCAL](katalog/ki-it-sicherheitskatalog.oscal.json) · [Quellen](quellen/quellenregister.json) | [Index](en/README.md#controls) · [OSCAL](en/ai-security-catalog.oscal.json) · [Sources](en/sources.json) |

## So starten Sie

1. **Datenweg wählen** · Kapitel 4 trennt den vollständig isolierten Betrieb von Cloud-Inferenz. Bei Cloud-Nutzung bleiben Dokumente und Rechteprüfung intern. Nur freigegebene Eingaben und Auszüge gehen an den Anbieter.
2. **Risiken prüfen** · Kapitel 8 bewertet neun Risiken für beide Szenarien. Über die Kennungen finden Sie die passenden Kontrollen in Kapitel 9. Für die Wissenssuche etwa führt `R-03` zu `KI-RAG-002`.
3. **Geschützt anpassen** · Prüfen Sie die Nutzungsrechte. Halten Sie interne Angaben in einer getrennten Fassung und stimmen Sie Anlage 1 auf die freigegebenen Funktionen ab.

**Geltung** · Kapitel 13 ordnet die Kontrollen BSI IT-Grundschutz und ISO/IEC-Kennungen zu. Maßgeblich ist der deutsche OSCAL-Katalog. Die Vorlage beschreibt Inferenz ohne Training oder Feinabstimmung. Sie erteilt keine Betriebsfreigabe. Für das Gesamtwerk wurde keine allgemeine Nutzungslizenz erteilt.

**Scope** · Chapter 13 maps controls to BSI IT-Grundschutz and ISO/IEC identifiers. The German OSCAL catalogue governs. Inference only, with no training or fine-tuning. The reference grants neither operational approval nor a general reuse licence.

[Prüfstand / Verification](dokumentation/PRÜFPROTOKOLL-1.0.0.md) · [Änderungen](CHANGELOG.md) · [Sicherheit](SECURITY.md)
