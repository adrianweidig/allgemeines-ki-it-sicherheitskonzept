# AI information security concept

**Maintenance paused on 14 December 2026 until further notice.** [Deutsch](../README.md) · [Release 1.0.0](https://github.com/adrianweidig/allgemeines-ki-it-sicherheitskonzept/releases/tag/v1.0.0)

This organisation-neutral reference extends an existing information security programme to chat, retrieval-augmented generation (RAG) and AI agents. It covers inference only. Training, fine-tuning and automatic learning from work data are excluded.

[Read the PDF](ai-information-security-concept.pdf) · [Word edition](ai-information-security-concept.docx) · [Signable briefing](annex-1-user-briefing.pdf) · [Briefing in Word](annex-1-user-briefing.docx)

![AI uses in two separate scenarios. In the air gap all processing stays internal. In the cloud only approved requests and context may leave the organisation.](media/umgebungsuebersicht.svg)

## How to apply the reference

1. **Choose a processing route in Chapter 4.** An air gap has no external network connection. Files enter via a controlled process. In the cloud scenario the organisation retains documents, preparation, embeddings, permissions and tools internally. Only authorised inputs and excerpts go to the approved model provider. Check KI-EXT-001 for permitted processing, storage, deletion and the training exclusion. Provider tools, external document preparation and classified information are outside this scenario.
2. **Trace one task through Chapters 8 and 9.** For example, a team wants answers from approved manuals. Check which manuals are current (KI-RAG-001), which passages each user may see after a permission change (R-03 and KI-RAG-002), what happens to embeddings and backups on deletion (KI-RAG-003) and who verifies the answer against the cited passages (KI-OUT-001).
3. **Reassess all nine risks.** Use actual data, impact and effective safeguards. Record the decision with the responsible roles in the existing process. Sample ratings confer no local risk acceptance. Check applicable law, contracts and current source versions independently. The mappings in Chapter 13 are indicative.
4. **Keep the operational edition separate.** Check reuse rights first. Assign the appropriate marking, recipients and storage in a protected environment. Keep real organisational data out of this public project. Record products, versions and capacities in the software inventory. Review changes under KI-VAL-002, including provider changes that may prevent a return to a previous version.
5. **Brief users on the approved scope.** Open Annex 1 in a PDF reader supporting digital signatures. After the briefing, fill in name, organisational unit, place and date. Verify the details before signing. The signature requests locking of all fields. Store completed forms internally. A signature acknowledges participation, understanding and commitment only.
6. **Obtain internal approval.** Have the responsible teams review the adapted catalogue and concept together. Apply existing procedures for monitoring, incidents and retirement.

## Controls

The [German OSCAL catalogue](../katalog/ki-it-sicherheitskatalog.oscal.json) is authoritative. The [English catalogue](ai-security-catalog.oscal.json) preserves its identifiers and references. In each control, read `statement` for the requirement, `guidance` for application, `rationale` for the reason and `source` for references. The `szenario` property identifies scope. KI-EXT-001 applies only to cloud use.

| Chapter | ID | Control |
|---|---|---|
| 9.1 | `KI-GEL-001` | AI supplement to the information security concept |
| 9.1 | `KI-GEL-002` | Protective markings and document control |
| 9.2 | `KI-GOV-001` | AI functions and software inventory |
| 9.2 | `KI-GOV-002` | AI use and user briefing |
| 9.3 | `KI-REC-001` | Permitted content in model context |
| 9.3 | `KI-REC-002` | Classification and release of AI content |
| 9.4 | `KI-GOV-003` | Assessment of AI-specific risks |
| 9.4 | `KI-THR-001` | Testing AI failure and misuse scenarios |
| 9.5 | `KI-ARC-002` | Processing boundaries by scenario |
| 9.6 | `KI-API-001` | Authentication and AI access rights |
| 9.6 | `KI-IAM-001` | Permissions for AI use and administration |
| 9.7 | `KI-API-002` | Server-side limits on model access |
| 9.8 | `KI-MOD-001` | Checking supplied models |
| 9.8 | `KI-MOD-002` | Replaceable model versions and stable aliases |
| 9.9 | `KI-TRN-001` | No changes to model weights |
| 9.10 | `KI-RAG-001` | Admitting documents to AI context |
| 9.10 | `KI-RAG-002` | End-to-end permission checks and index separation |
| 9.10 | `KI-RAG-003` | Protection of derived data |
| 9.10 | `KI-RAG-004` | Personal content and shared knowledge bases |
| 9.11 | `KI-AGT-001` | Project agents in the user session |
| 9.11 | `KI-AGT-002` | Approved model destinations for agents |
| 9.12 | `KI-PMT-001` | Separating tasks from data |
| 9.13 | `KI-OUT-001` | Review and use of AI results |
| 9.14 | `KI-TOL-001` | Authorisation of agent actions |
| 9.14 | `KI-TOL-002` | Server-side AI tools and internal execution |
| 9.15 | `KI-THR-002` | Limits on AI tasks |
| 9.16 | `KI-VAL-001` | Testing models and AI functions |
| 9.17 | `KI-VAL-002` | Updating the concept when AI use changes |
| 9.18 | `KI-OPS-001` | AI content in logs |
| 9.19 | `KI-OPS-002` | Handling AI anomalies |
| 9.20 | `KI-OPS-003` | Consistency after restoring AI data |
| 9.21 | `KI-DEC-001` | Removing obsolete AI assets |
| 9.22 | `KI-EXT-001` | Approved cloud processing |
| 9.22 | `KI-EXT-002` | Permitted fallback destinations |

## Risk index

Find `ki-gov-003-risk-register` in the catalogue. Each risk carries its air-gap rating and a nested `cloud-assessment`. Chapter 8.3 presents the two ratings side by side.

| ID | Event | Related controls |
|---|---|---|
| R-01 | An injected instruction triggers an action outside the assigned task. | KI-PMT-001, KI-TOL-001, KI-AGT-001, KI-THR-001 |
| R-02 | An unsuitable or changed model version affects results or suggested actions. | KI-MOD-001, KI-TOL-002, KI-VAL-002 |
| R-03 | A search result or summary exposes information to unauthorised recipients. | KI-RAG-002, KI-RAG-003, KI-RAG-004, KI-REC-001 |
| R-04 | Model access bypasses intended user or function permissions. | KI-API-001, KI-IAM-001 |
| R-05 | Conversation or document content remains accessible without authorisation in logs or context copies. | KI-OPS-001, KI-RAG-004, KI-REC-002 |
| R-06 | Excessive requests or agent loops reduce available AI capacity. | KI-GOV-002, KI-THR-002, KI-OPS-003 |
| R-07 | An erroneous AI result is adopted and leads to a wrong decision. | KI-OUT-001, KI-VAL-001, KI-TOL-001 |
| R-08 | An unapproved model route processes content outside the permitted scope or uses it for training. | KI-ARC-002, KI-EXT-001, KI-EXT-002, KI-TRN-001 |
| R-09 | A change to the model or preparation process causes inconsistent search collections and incorrect context. | KI-MOD-002, KI-VAL-001, KI-VAL-002, KI-OPS-003 |

## Sources and verification

The [source register](sources.json) records 41 sources, their original titles, English summaries, review dates and linked controls. Match a control’s reference UUID to a resource in OSCAL back matter. Some sources provide background only. ISO references use public metadata. The [diagram guide](diagrams/README.md) links all eight editable illustrations.

See the [verification record](../dokumentation/PRÜFPROTOKOLL-1.0.0.md) for limitations and the [build commands](../dokumentation/CI_CD.md) for Word and PDF generation. The documents provide no certification or deployment approval. No general reuse licence has been granted for the collection.
