import json
import zipfile
from pathlib import Path
from sprites.sprite_manager import SpriteManager
from blocks.block_builder import BlockBuilder
from assets.asset_manager import AssetManager
from game.game_spec import GameSpec

DEFAULT_BACKDROP = b'<svg xmlns="http://www.w3.org/2000/svg" width="480" height="360"><rect width="480" height="360" fill="#ffffff"/></svg>'
BACKDROP_ID = "cd21514d0531fdffb22204e0ec5ed84a"

class ProjectBuilder:
    def __init__(self):
        self.sprite_manager = SpriteManager()
        self.block_builder = BlockBuilder()
        self.asset_manager = AssetManager()

    def build(self, spec, output_path):
        if isinstance(spec, dict):
            spec = GameSpec(**spec)
        sprite = self.sprite_manager.create_player()
        project = {
            "targets": [
                {
                    "isStage": True, "name": "Stage", "variables": {}, "lists": {},
                    "broadcasts": {}, "blocks": {}, "comments": {}, "currentCostume": 0,
                    "costumes": [{
                        "name": "backdrop1", "bitmapResolution": 1, "dataFormat": "svg",
                        "assetId": BACKDROP_ID, "md5ext": BACKDROP_ID + ".svg",
                        "rotationCenterX": 240, "rotationCenterY": 180
                    }],
                    "sounds": [], "volume": 100, "layerOrder": 0, "tempo": 60,
                    "videoTransparency": 50, "videoState": "on",
                    "textToSpeechLanguage": None
                },
                {
                    "isStage": False, "name": sprite["name"], "variables": {}, "lists": {},
                    "broadcasts": {}, "blocks": self.block_builder.build_player_blocks(),
                    "comments": {}, "currentCostume": 0, "costumes": [sprite["costume"]],
                    "sounds": [], "volume": 100, "layerOrder": 1, "visible": True,
                    "x": 0, "y": 0, "size": 100, "direction": 90, "draggable": False,
                    "rotationStyle": "all around"
                }
            ],
            "monitors": [], "extensions": [],
            "meta": {"semver": "3.0.0", "vm": "0.2.0", "agent": "KZ_SCRATCHER"}
        }
        path = Path(output_path)
        path.parent.mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as archive:
            archive.writestr("project.json", json.dumps(project, ensure_ascii=False))
            for name, data in self.asset_manager.collect(sprite).items():
                archive.writestr(name, data)
            archive.writestr(BACKDROP_ID + ".svg", DEFAULT_BACKDROP)
        return path
