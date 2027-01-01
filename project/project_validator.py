import json
import zipfile

class ProjectValidator:
    def validate(self, path):
        with zipfile.ZipFile(path, "r") as archive:
            if archive.testzip() is not None:
                raise ValueError("SB3 archive integrity check failed.")
            if "project.json" not in archive.namelist():
                raise ValueError("project.json is missing.")
            project = json.loads(archive.read("project.json").decode("utf-8"))
        targets = project.get("targets", [])
        if len(targets) < 2 or not targets[0].get("isStage"):
            raise ValueError("Stage or player sprite is missing.")
        return {"valid": True, "targets": len(targets),
                "sprites": sum(not target.get("isStage", False) for target in targets)}
