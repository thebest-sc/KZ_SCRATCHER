# KZ_SCRATCHER

Standalone Scratch starter-game generator.

## Requirements
- Python 3.10+
- Tkinter
- Optional: Ollama with `qwen2.5:3b`

## Install and run
```bash
python -m pip install -r requirements.txt
python main.py
```

If Ollama is installed:
```bash
ollama pull qwen2.5:3b
```

Write a game idea, choose where to save it, then open the generated `.sb3` file in Scratch.

## Current version
This is a working foundation. It generates a Scratch project with a player sprite and arrow-key movement. The local Ollama model can help name and describe the game, but advanced mechanics (enemies, collision, levels, scoring, and full game logic) are not implemented yet.
