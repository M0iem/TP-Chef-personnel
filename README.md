# 🍳 ChefAIA - Personal AI Chef Assistant

An intelligent AI agent that works as your personal chef assistant.  
It suggests recipes based on available ingredients while remembering your preferences, dietary restrictions, allergies, and disliked ingredients.

![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

---

## ✨ Features

- 🧠 **Memory System**
  - Remembers favorite cuisines
  - Stores dietary restrictions
  - Saves allergies and disliked ingredients

- 🌐 **Web Recipe Search**
  - Finds real recipes using DuckDuckGo search

- 📚 **RAG Knowledge Base**
  - Uses local culinary knowledge
  - Ingredient pairings
  - Cooking techniques

- 💬 **Interactive CLI**
  - Simple command-line interface

- 🔒 **Privacy**
  - User data stored locally in JSON format

---

## 🚀 Installation

### Requirements

- Python 3.7+
- pip

### Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/ai-chef-agent.git

cd ai-chef-agent
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Run the agent

```bash
python chef_agent.py
```

---

## 📖 Usage

Enter your available ingredients:

```text
chicken, tomatoes, garlic, onion
```

The agent will:

1. Analyze your ingredients
2. Search recipes
3. Use its culinary knowledge
4. Generate a personalized suggestion

Example:

```text
👨‍🍳 Welcome to ChefAIA!

Ingredients:
pasta, tomatoes, basil, garlic


🌐 Searching recipes...

🍽️ Recipe suggestion:
Classic Tomato Basil Pasta


💡 Custom idea:
Try combining pasta with tomatoes,
garlic and basil for a personalized dish.
```

---

## 🏗️ Architecture

```
                 CHEFAIA AGENT

        ┌─────────────────────┐
        │   System Message    │
        │   Chef Personality  │
        └─────────────────────┘

        ┌─────────────────────┐
        │   Memory System     │
        │   JSON Storage      │
        └─────────────────────┘

        ┌─────────────────────┐
        │   RAG Knowledge     │
        │   Culinary Data     │
        └─────────────────────┘

        ┌─────────────────────┐
        │   Web Search        │
        │   Recipe Generator  │
        └─────────────────────┘
```

---

## 🧩 Components

| Component | Description |
|---|---|
| System Message | Defines AI chef role and behavior |
| Memory System | Stores user preferences |
| RAG Knowledge Base | Culinary information |
| Web Search Tool | Finds online recipes |
| Agent Logic | Generates personalized answers |

---

## 📁 Project Structure

```
ai-chef-agent/

├── chef_agent.py
├── memory.json
├── README.md
├── requirements.txt
└── .gitignore
```

---

## 🛠️ Technologies Used

- Python
- Web Scraping
- DuckDuckGo Search
- JSON Memory Storage
- RAG Architecture
- AI Agent Concept

---

## 📦 Dependencies

```
requests
beautifulsoup4
duckduckgo-search
```

---

## 🔮 Future Improvements

- Add a graphical interface
- Connect with an LLM API
- Add image recognition for ingredients
- Improve recipe recommendations

---

## 📝 License

This project is licensed under the MIT License.

---

Made with ❤️ and lots of ☕ by meriem yafir