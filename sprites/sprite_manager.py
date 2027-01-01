from sprites.costume_manager import player_svg, asset_id

class SpriteManager:
    def create_player(self):
        data = player_svg()
        digest = asset_id(data)
        return {
            "name": "Player",
            "data": data,
            "costume": {
                "name": "player", "bitmapResolution": 1, "dataFormat": "svg",
                "assetId": digest, "md5ext": digest + ".svg",
                "rotationCenterX": 50, "rotationCenterY": 50
            }
        }
