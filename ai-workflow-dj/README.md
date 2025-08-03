# 🪄 AI Workflow DJ

Turn natural language into working multi-step automations.

## ✨ Example Prompt
```
When a support ticket mentions 'refund', tag it urgent, notify Sarah, and summarize the thread.
```

## 🧠 What It Does
- Parses natural text into trigger, conditions, and actions
- Composes structured automation logic
- Designed to export into Zapier, n8n, or Make.com formats

## 🛠️ Setup
```bash
git clone https://github.com/yourusername/ai-workflow-dj.git
cd ai-workflow-dj
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

Create a `.env` file:
```env
OPENAI_API_KEY=your_key_here
```

Run the app:
```bash
streamlit run app/main.py
```

## 🧩 Output Format
```json
{
  "type": "automation",
  "trigger": "support ticket mentions 'refund'",
  "conditions": [],
  "steps": [
    "tag ticket as urgent",
    "notify Sarah",
    "summarize the thread"
  ]
}
```

---
Ready to integrate with real workflow tools. Extend it to export to Zapier/n8n schema next!
