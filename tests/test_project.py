import tempfile
import unittest
from pathlib import Path
from game.game_spec import GameSpec
from project.project_builder import ProjectBuilder
from project.project_validator import ProjectValidator

class ProjectTests(unittest.TestCase):
    def test_sb3_is_created(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "sample.sb3"
            ProjectBuilder().build(GameSpec(), path)
            result = ProjectValidator().validate(path)
            self.assertTrue(result["valid"])
            self.assertEqual(result["sprites"], 1)

if __name__ == "__main__":
    unittest.main()
