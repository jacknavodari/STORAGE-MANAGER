# 📦 Storage Manager - AI-Powered Home Inventory

A portable, offline-first storage management application with AI assistant capabilities. Built for managing your home inventory with natural language commands.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![Offline](https://img.shields.io/badge/Offline-First-orange.svg)

## ✨ Features

### 🗣️ AI-Powered Chat Interface
- **Add items naturally**: Say *"I have screwdriver on shelf blue"* - AI extracts details automatically
- **Delete items**: Say *"remove hammer"* - AI finds and confirms before deletion
- **Search inventory**: Ask *"Where is my drill?"* or *"What's in the garage?"*
- **Smart confirmation**: All changes require your approval before saving

### 🎨 Dual Theme Support
- **Dark Mode**: Deep blue/gray theme for comfortable night use
- **Light Mode**: Warm yellowish-orange theme for daytime

### 💾 Data Persistence
- **Auto-save**: All changes automatically saved to `inventory_data.json`
- **Import/Export**: Compatible with other storage apps (JSON format)
- **Portable**: Copy the folder anywhere - your data travels with you

### 🔒 Safe Operations
- **3-click wipe confirmation**: Prevents accidental data loss
- **Modal verification**: Type "WIPE" to confirm bulk deletion
- **Item-level delete**: Remove individual items with confirmation

## 🚀 Quick Start

### Prerequisites
1. **Python 3.8+** - [Download here](https://www.python.org/downloads/)
2. **Ollama** (optional, for AI features) - [Download here](https://ollama.ai/)

### Installation

1. **Download** this repository or copy the `StorageManager` folder
2. **No installation needed** - it's portable!
3. **Double-click** `START_STORAGE.bat` to run

### First Time Setup

```bash
# If using Ollama for AI features:
ollama pull translategemma  # Or any model you prefer
ollama pull bge-m3          # For embedding/semantic search (optional)
```

## 📖 Usage

### Adding Items
1. Click the **AI Assistant** tab
2. Type: *"I have blue toolbox in garage shelf 2"*
3. AI will extract: Name, Location, Tags
4. Reply **"yes"** to confirm

### Deleting Items
- **Single item**: Click 🗑️ on any item card
- **Via chat**: Say *"remove screwdriver"* then confirm with *"yes"*
- **Wipe all**: Click "Wipe Inventory" 3 times + type "WIPE"

### Importing from Other Apps
The app supports **multiple JSON formats**:

#### Format 1: Flat List (Standard)
```json
[
  {"name": "Hammer", "location": "Garage", "tags": "tools, heavy"},
  {"item_name": "Drill", "loc": "Shelf A", "category": "power tools"}
]
```

#### Format 2: Box Storage (Your Format)
```json
{
  "shelves": [],
  "boxes": [
    {
      "id": 1,
      "type": "box",
      "number": 1,
      "items": ["hammer", "screwdriver", "pliers"]
    },
    {
      "id": 2,
      "type": "box", 
      "number": 2,
      "items": ["tv parts", "laptop motherboard"]
    }
  ]
}
```

#### Format 3: Container Storage
```json
{
  "containers": [
    {
      "name": "Garage Shelf 1",
      "type": "shelf",
      "items": ["paint", "brushes"]
    }
  ]
}
```

The app **auto-detects** the format and converts everything to a unified inventory!

## 🎯 Keyboard Shortcuts

| Key | Action |
|-----|--------|
| `Enter` | Send message |
| `Shift+Enter` | New line in chat |
| `F12` | Open browser dev tools (debug) |

## 📁 File Structure

```
StorageManager/
├── START_STORAGE.bat    # Double-click to run (Windows)
├── run_storage.py       # Python server
├── index.html           # Web interface
├── inventory_data.json  # Your saved data (auto-created)
└── README.md           # This file
```

## ⚙️ Configuration

### AI Settings (In-App)
- **AI Provider**: Ollama or LM Studio
- **Endpoint URL**: Default `http://localhost:11434`
- **Chat Model**: Your preferred conversation model
- **Embedding Model**: For semantic search (optional)

### Recommended Ollama Models
```bash
# Chat/Translation
ollama pull translategemma

# General purpose
ollama pull llama3
ollama pull qwen2.5

# Embeddings (semantic search)
ollama pull bge-m3
ollama pull nomic-embed-text
```

## 🔧 Troubleshooting

### "Ollama not running" error
```bash
# Start Ollama service
ollama serve
```

### Models not loading
1. Make sure Ollama is running: `ollama list`
2. Click the refresh button (🔄) next to model selector
3. Check browser console (F12) for errors

### App won't start
1. Make sure Python is installed: `python --version`
2. Check if port 8020 is available
3. Run `run_storage.py` directly to see error messages

## 🌐 Browser Support

- ✅ Chrome / Edge (Chromium)
- ✅ Firefox
- ✅ Safari

## 📝 Data Format

Your inventory is saved in `inventory_data.json`:
```json
[
  {
    "name": "Blue Toolbox",
    "location": "Garage Shelf 2",
    "tags": "tools, storage, blue"
  }
]
```

## 🔐 Privacy

- **100% Offline**: All data stays on your computer
- **No Cloud**: Nothing is sent to external servers
- **Local AI**: Uses your local Ollama instance
- **Your Data**: Stored in plain JSON format

## 🛠️ Development

### Running Directly
```bash
# Start the server
python run_storage.py

# Or use the batch file
START_STORAGE.bat
```

### Server Details
- **Port**: 8020
- **URL**: http://localhost:8020
- **API Endpoints**:
  - `GET /api/load` - Load inventory data
  - `POST /api/save` - Save inventory data
  - `GET/POST /proxy` - Proxy for AI requests

## 📄 License

MIT License - Feel free to use, modify, and share!

## 🤝 Contributing

Suggestions and improvements are welcome! This app is designed to be simple, portable, and useful.

## 💡 Tips

1. **Backup your data**: Export regularly or backup `inventory_data.json`
2. **Use descriptive tags**: Makes searching easier
3. **Be specific with locations**: "Garage Shelf 2, Top Box" vs just "Garage"
4. **Voice input**: Use your browser's voice typing for hands-free operation

---

**Made with ❤️ for organizing your space**

*Move the folder anywhere, double-click START_STORAGE.bat, and you're ready to go!*
