"""No-network OpenAI Skill metadata contract smoke checks."""
from pathlib import Path
import re
import unittest

ROOT=Path(__file__).resolve().parents[1]

class OpenAIMetadataChecks(unittest.TestCase):
    def test_supported_product_identifiers(self):
        text=(ROOT/'agents/openai.yaml').read_text(encoding='utf-8')
        section=text.split('policy:',1)[-1].split('allow_implicit_invocation:',1)[0]
        self.assertIn('products:',section)
        products=re.findall(r'^\s*-\s*([A-Za-z][A-Za-z0-9_-]*)\s*$',section,re.M)
        self.assertEqual(set(products),{'CHAT','CODEX'})
        self.assertEqual(len(products),2)
    def test_local_icon_assets(self):
        text=(ROOT/'agents/openai.yaml').read_text(encoding='utf-8')
        for field in ('icon_small','icon_large'):
            m=re.search(r'^\s*'+field+r':\s*(\S+)\s*$',text,re.M)
            self.assertIsNotNone(m)
            path=Path(m.group(1).strip('"\''))
            self.assertFalse(path.is_absolute())
            self.assertNotIn('..',path.parts)
            self.assertTrue((ROOT/path).is_file())
if __name__=='__main__':unittest.main()
