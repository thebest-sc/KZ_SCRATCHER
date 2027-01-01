class AssetManager:
    def collect(self, sprite):
        costume = sprite["costume"]
        return {costume["md5ext"]: sprite["data"]}
