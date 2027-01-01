# KZ_SCRATCHER

**KZ_SCRATCHER** is an AI-powered Scratch 3 game generation project. It aims to transform users' game ideas into Scratch projects by analyzing prompts, planning game mechanics, creating characters, and generating `.sb3` files.

The project uses **Ollama** to run AI models locally, so no external API key is required.

## ✨ Features

- Local AI support with Ollama.
- Natural language game generation.
- Game character and scene planning.
- Character costume and visual generation.
- Open-license asset search through Wikimedia Commons.
- Programmatic Scratch block generation.
- Generated project validation.
- Scratch 3 `.sb3` project export.
- Tkinter-based desktop interface.

## 🖥️ Requirements

- Windows 10 or Windows 11
- Python 3.12 or later
- Ollama
- Internet connection (for Wikimedia Commons asset searches)

## 📦 Installation

### 1. Clone the Repository

```bash
git clone https://github.com/thebest-sc/KZ_SCRATCHER.git
```

Navigate to the project directory:

```bash
cd "$HOME\Downloads\KZ_SCRATCHER-main"
```

### 2. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 3. Install Ollama

Download and install Ollama from its official website:

https://ollama.com/

Download the default AI model:

```bash
ollama pull qwen2.5:3b
```

### 4. Run the Application

```bash
python main.py
```

## 🎮 How to Use

1. Launch KZ_SCRATCHER.
2. Enter your game idea in the game creation area.
3. Describe the game you want to create.

**Example prompt:**

```text
Create an RPG game inspired by Deltarune.
Include a main character, enemies, and a boss.
Add a dialogue system and multiple scenes.
```

4. Wait for the AI to analyze your idea.
5. Allow the game plan to be generated.
6. Wait for the project creation and validation process.
7. Open the generated `.sb3` file in Scratch 3.

## 📁 Project Structure

```text
KZ_SCRATCHER/
│
├── main.py
├── config.py
├── requirements.txt
├── README.md
│
├── core/
│   ├── ai_brain.py
│   ├── planner.py
│   └── task_manager.py
│
├── game/
│   ├── game_spec.py
│   └── game_planner.py
│
├── sprites/
│   ├── costume_manager.py
│   ├── sprite_manager.py
│   └── sprite_library.py
│
├── asset_search/
│   ├── __init__.py
│   └── search_engine.py
│
├── assets/
│   └── asset_manager.py
│
├── blocks/
│   ├── block_builder.py
│   └── block_validator.py
│
├── project/
│   ├── sb3_writer.py
│   ├── project_builder.py
│   └── project_validator.py
│
├── interface/
│   └── window.py
│
├── testing/
│   └── project_tester.py
│
├── tests/
│   └── test_project.py
│
├── data/
└── output/
```

## 🧪 Testing

Run the basic project checks:

```bash
python main.py --check
```

Run the test suite:

```bash
python main.py --test
```

Check Python files for syntax errors:

```bash
python -m compileall .
```

## 📂 Output

Generated Scratch projects are saved in the `output/` directory.

The generated files use the `.sb3` extension and can be opened using the Scratch 3 editor:

https://scratch.mit.edu/projects/editor/

## 🧠 AI Model

KZ_SCRATCHER is configured to use the `qwen2.5:3b` model through Ollama.

The model configuration can be changed in `config.py`.

**Default Ollama API endpoint:**

```text
http://localhost:11434/api/chat
```

**Default model:**

```text
qwen2.5:3b
```

## ⚠️ Known Limitations

- Generated game complexity depends on the AI model.
- Not all Scratch features may be supported yet.
- Passing validation tests does not guarantee that every game behavior will work correctly in the Scratch editor.
- Asset searching is currently limited to Wikimedia Commons.
- Asset licenses and usage conditions should be checked before redistribution.

## 📜 License

This project has not yet been released under an open-source license.

---

**KZ_SCRATCHER**

*Turn your ideas into Scratch games.*
