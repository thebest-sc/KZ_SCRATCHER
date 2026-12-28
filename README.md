# KZ_SCRATCHER

**Turn your ideas into Scratch games with the help of local AI.**

KZ_SCRATCHER is a Python-based project designed to generate Scratch 3 game projects using locally running AI models. It uses Ollama and Qwen 2.5 3B to analyze game ideas, plan characters and scenes, and generate `.sb3` project files.

## ✨ Features

- Local AI integration with Ollama.
- Natural-language game idea processing.
- Game character and scene planning.
- Sprite and costume generation.
- Scratch block generation.
- `.sb3` project creation.
- Image search through Wikimedia Commons.
- Project validation tools.
- Desktop interface built with Tkinter.

## 🛠️ Requirements

Before running KZ_SCRATCHER, make sure you have:

- Windows 10 or Windows 11.
- Python 3.12 or newer.
- [Ollama](https://ollama.com/).
- Git (optional).

## 📥 Installation

### 1. Download the project

Clone the repository:

```bash
git clone https://github.com/thebest-sc/KZ_SCRATCHER.git
```

Or download the repository as a ZIP file and extract it.

### 2. Open the project folder

```bash
cd KZ_SCRATCHER
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Install the AI model

Make sure Ollama is installed and running.

Download Qwen 2.5 3B:

```bash
ollama pull qwen2.5:3b
```

The default model configuration is:

```python
OLLAMA_URL = "http://localhost:11434/api/chat"
OLLAMA_MODEL = "qwen2.5:3b"
```

## 🚀 Running KZ_SCRATCHER

Start the application:

```bash
python main.py
```

The desktop interface should open.

Enter your game idea and let KZ_SCRATCHER process it.

## 🧪 Testing

Run the project tests:

```bash
python main.py --test
```

Check the project configuration:

```bash
python main.py --check
```

## 📁 Project Structure

```text
KZ_SCRATCHER/
│
├── main.py
├── config.py
├── requirements.txt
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

## 📦 Output

Generated Scratch projects are saved in the `output/` directory.

You can open `.sb3` files with:

- [Scratch](https://scratch.mit.edu/)
- Scratch Desktop

## 🔒 Privacy

KZ_SCRATCHER is designed to use a locally running AI model through Ollama. AI requests are sent to the local Ollama service rather than requiring a cloud AI API key.

External asset searches may connect to Wikimedia Commons.

## 🧰 Technologies

- Python
- Ollama
- Qwen 2.5 3B
- Tkinter
- Scratch 3 SB3 format
- Wikimedia Commons API

## 📌 Project Status

KZ_SCRATCHER is under development. Some advanced game-generation features and Scratch compatibility improvements may still be in progress.

## 📄 License

No license has been specified yet.

---

**KZ_SCRATCHER — From an idea to a Scratch game.**
