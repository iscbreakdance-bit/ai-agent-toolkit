import contextlib
import io
import json
from pathlib import Path
import tempfile
import unittest
from agent_toolkit.__main__ import load_skills, main

ROOT = Path(__file__).resolve().parents[1] / 'skills'

class SkillsTests(unittest.TestCase):
    def test_bundled_skills(self):
        self.assertEqual(set(load_skills(ROOT)), {'workflow-planner', 'creative-quality-control', 'video-editing', 'shot-director', 'video-analysis', 'local-ai-diagnostics', 'geodata-city-modelling'})

    def test_export(self):
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            main(['--skills-dir', str(ROOT), 'export'])
        self.assertIn('video-editing', json.loads(output.getvalue()))

    def test_invalid_metadata(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'broken'
            path.mkdir()
            (path / 'SKILL.md').write_text('invalid', encoding='utf-8')
            with self.assertRaises(ValueError):
                load_skills(Path(directory))

    def test_missing_directory(self):
        with tempfile.TemporaryDirectory() as directory:
            with self.assertRaises(ValueError):
                load_skills(Path(directory) / 'absent')

if __name__ == '__main__':
    unittest.main()
