"""Check parity without translating machine identifiers or source titles."""
import copy
import hashlib
import sys
import unittest
from pathlib import Path

from docx import Document
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'validierung'))
import validiere_projekt as v

EN = ROOT / 'en'
RATINGS = dict(zip(
    'selten|mittel|häufig|sehr häufig|gering|hoch|sehr hoch|vernachlässigbar|begrenzt|beträchtlich|existenzbedrohend'.split('|'),
    'rare|medium|frequent|very frequent|low|high|very high|negligible|limited|significant|existential'.split('|'),
    strict=True,
))


def structure(item, german=False):
    """Include nested assessments and references, keeping their order."""
    values = []
    for prop in item.get('props', []):
        name, value = prop['name'], prop['value']
        if name.startswith(('initial-', 'residual-')):
            values.append((name, RATINGS[value] if german else value))
        elif name in ('alt-identifier', 'szenario', 'mapping-iso', 'mapping-bsi-it-grundschutz'):
            values.append((name, value))
    return (item['id'], item.get('name'), values,
            [link['href'] for link in item.get('links', [])],
            [structure(child, german) for key in ('controls', 'parts') for child in item.get(key, [])])


class Editions(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.de = v.lade_json(v.KATALOG_PFAD)['catalog']
        cls.en = v.lade_json(EN / 'ai-security-catalog.oscal.json')['catalog']

    def test_catalogue(self):
        v.oscal_validator(v.lade_json(v.OSCAL_SCHEMA_PFAD)).validate({'catalog': self.en})
        self.assertNotEqual(self.de['uuid'], self.en['uuid'])
        self.assertEqual(self.de['metadata']['version'], self.en['metadata']['version'])
        self.assertEqual([structure(g, True) for g in self.de['groups']],
                         [structure(g) for g in self.en['groups']])
        for item in v.katalogkontrollen({'catalog': self.en}):
            self.assertEqual(v.eigenschaft(item, 'modalitaet'), ['MUST'])

    def test_rating_change_detected(self):
        risk = next(p for c in v.katalogkontrollen({'catalog': self.en})
                    for p in c['parts'] if p['name'] == 'risk-register')['parts'][0]
        changed = copy.deepcopy(risk)
        cloud = next(p for p in changed['parts'] if p['name'] == 'cloud-assessment')
        next(p for p in cloud['props'] if p['name'] == 'residual-risk')['value'] = 'very high'
        self.assertNotEqual(structure(risk), structure(changed))

    def test_sources(self):
        sources = v.lade_json(EN / 'sources.json')
        self.assertEqual(self.de['metadata']['version'], sources['version'])
        for de, en, resource in zip(v.lade_json(v.REGISTER_PFAD)['quellen'], sources['sources'],
                                    self.en['back-matter']['resources'], strict=True):
            self.assertEqual((de['id'], de['oscal_uuid'], de['öffentliche_url'], de['abgeleitete_kontrollen']),
                             (en['id'], en['uuid'], en['url'], en['controls']))
            self.assertEqual(en['uuid'], resource['uuid'])
            self.assertEqual(en['url'], resource['rlinks'][0]['href'])
            self.assertEqual(len(en['notes']), len(de['verwendete_fundstellen']))

    def test_diagrams(self):
        diagrams = v.lade_json(EN / 'diagrams/manifest.json')['diagramme']
        self.assertEqual(len(diagrams), 8)
        for item in diagrams:
            for kind in ('quelle', 'png', 'svg'):
                digest = hashlib.sha256((ROOT / item[kind]).read_bytes()).hexdigest()
                self.assertEqual(item[kind + '_sha256'], digest, item[kind])

    def test_english_documents(self):
        for name in ('ai-information-security-concept', 'annex-1-user-briefing'):
            doc = Document(EN / (name + '.docx'))
            pdf = PdfReader(EN / (name + '.pdf'))
            self.assertEqual(doc.core_properties.title, pdf.metadata.title)
            self.assertFalse(doc.core_properties.author or doc.core_properties.last_modified_by or pdf.metadata.author)
            self.assertEqual('en-GB', doc.core_properties.language)
            if name.startswith('annex'):
                self.assertIn(len(pdf.pages), (1, 2))
                fields = pdf.get_fields()
                widgets = [a.get_object() for p in pdf.pages for a in p['/Annots']]
                self.assertEqual(set(fields), {w['/T'] for w in widgets})
                self.assertEqual(sorted(f['/FT'] for f in fields.values()), ['/Sig', '/Tx', '/Tx', '/Tx'])
                self.assertTrue(all(not w.get('/V') and w['/AP']['/N'].get_data() for w in widgets))
                continue
            self.assertEqual(len(doc.inline_shapes), 8)
            self.assertTrue(all(s._inline.docPr.get('descr') for s in doc.inline_shapes))
            self.assertEqual(12, len(doc.tables))
            paragraphs = {p.text for p in doc.paragraphs}
            self.assertNotIn('Contents will be updated on export.', paragraphs)
            text = ''.join(''.join(p.extract_text().split()) for p in pdf.pages)
            self.assertIn('Version' + self.en['metadata']['version'], text)
            for c in v.katalogkontrollen({'catalog': self.en}):
                self.assertIn(c['id'].upper(), text)
                for part in c['parts']:
                    if part['name'] in ('statement', 'guidance'):
                        self.assertIn(part['prose'], paragraphs)
