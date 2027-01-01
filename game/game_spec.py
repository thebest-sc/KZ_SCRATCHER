from dataclasses import dataclass, field

@dataclass
class GameSpec:
    title: str = "KZ Adventure"
    genre: str = "Adventure"
    description: str = "A Scratch starter game."
    features: list = field(default_factory=lambda: ["Arrow-key movement"])
