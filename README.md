# 👨‍🍳 Chef IA (Local Personal Chef)

A local AI-powered cooking assistant that suggests recipes based on the ingredients you have at home. Built using LangChain, Ollama, and a web search tool, this assistant adapts to your dietary needs and kitchen constraints.

---

## 🚀 Features

- 🧠 Personalized cooking assistant
- 🥗 Takes into account:
  - Dietary restrictions (e.g. lactose intolerance)
  - User preferences (quick meals under 30 minutes)
  - Available kitchen equipment (no oven, etc.)
- 🌐 Uses DuckDuckGo Search to find ingredient substitutes when needed
- 💬 Interactive chat loop in the terminal
- 🏠 Runs fully locally using Ollama

---

## 📦 Requirements

Make sure you have the following installed:

- Python 3.9+
- Ollama running locally

Install dependencies:

```bash
pip install langchain langchain-community langchain-core langchain-ollama
```

---

## ⚙️ Setup

### 1. Start Ollama

Make sure Ollama is running in the background:

```bash
ollama run qwen3.5:4b
```

### 2. Save the script

Save your file as:

```bash
Personal_Chef.py
```

### 3. Run the assistant

```bash
python Personal_Chef.py
```

---

## 💡 How It Works

1. You enter ingredients you have in your fridge.
2. The AI:
   - Analyzes your input
   - Checks dietary constraints (e.g. lactose intolerance)
   - Uses web search if substitution is needed
3. It returns:
   - 🍽️ Recipe title
   - 🧾 Ingredients list (adapted)
   - ⏱️ Preparation time
   - 👨‍🍳 Step-by-step instructions

---

## 🧠 User Memory (Customizable)

The assistant includes a predefined user profile:

```text
- Allergies : Aucune
- Régime : Intolérant au lactose
- Préférences : Repas rapides (< 30 minutes)
- Équipement : Pas de four
```

You can modify this directly in the script.

---

## 🛠️ Configuration

- Model: `qwen3.5:4b`
- Temperature: `0.7`
- Max iterations: `3`

---

## 🧪 Example

```bash
Vous (Ingrédients) > poulet, riz, crème
```

Output:
- Suggests a lactose-free alternative  
- Provides a quick recipe under 30 minutes  

---

## ❌ Exit

Type any of the following to quit:

```
exit
quit
stop
q
```

---

## ⚠️ Notes

- Ensure Ollama is running, otherwise the script will fail.
- The assistant may occasionally use web search, which requires internet access.
- Designed for local use — no cloud APIs required.

---


## 🧑‍💻 Author

Built as a local AI agent project using LangChain + Ollama.