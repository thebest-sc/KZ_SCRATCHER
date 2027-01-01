import re
from game.game_spec import GameSpec

class GamePlanner:
    def plan(self, prompt):
        text = prompt.lower()
        genre = "Platformer" if any(x in text for x in ("platform", "zıpla", "jump")) else "Adventure"
        if any(x in text for x in ("yarış", "araba", "race")):
            genre = "Racing"
        if any(x in text for x in ("uzay", "space")):
            genre = "Space"
        title = self._title(prompt)
        features = ["Arrow-key movement"]
        for words, feature in [
            (("düşman", "enemy", "rakip"), "Enemy system requested"),
            (("skor", "score", "puan"), "Score system requested"),
            (("can", "health", "kalp"), "Health system requested"),
            (("bölüm", "level", "seviye"), "Level progression requested")
        ]:
            if any(word in text for word in words):
                features.append(feature)
        return GameSpec(title, genre, prompt.strip(), features)

    def normalize(self, data, prompt):
        features = data.get("features", ["Arrow-key movement"])
        if not isinstance(features, list):
            features = ["Arrow-key movement"]
        return GameSpec(
            str(data.get("title") or self._title(prompt))[:50],
            str(data.get("genre") or "Adventure")[:30],
            str(data.get("description") or prompt)[:500],
            [str(x)[:100] for x in features[:12]]
        )

    @staticmethod
    def _title(prompt):
        clean = re.sub(r"[^a-zA-Z0-9ğüşöçıİĞÜŞÖÇ ]", "", prompt).strip()
        return " ".join(clean.split()[:4]).title() or "KZ Adventure"
