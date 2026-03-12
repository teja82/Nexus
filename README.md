# ⚡ NEXUS AI Assistant

An advanced **multi-mode AI assistant built with Streamlit and Groq LLM API** that provides intelligent responses for **medical guidance, coding assistance, document summarization, and general AI queries**.

NEXUS offers a **modern chat interface, multiple AI modes, file uploads, persistent chat history, and powerful LLM models**.

---

# 🚀 Features

## 🧠 Multi-Mode AI System

NEXUS provides specialized AI assistants for different tasks:

### ⚕️ Medical Assistant
- Symptom explanations
- Health condition guidance
- Medication information
- Evidence-based medical responses
- Safety reminders to consult healthcare professionals

### 💻 Coding Assistant
- Code debugging
- Code explanation
- Algorithm guidance
- Supports multiple programming languages
- Generates optimized and clean code

### 📄 Document Summarizer
- Upload documents
- Extract key insights
- Generate structured summaries
- Highlight important statistics and information

### 🌐 General AI Assistant
- Research assistance
- Writing support
- Problem solving
- Concept explanations
- Knowledge queries

---

# 📂 File Upload Support

Users can upload files and ask questions about them.

### Supported file formats

```
.py
.js
.ts
.java
.cpp
.txt
.md
.pdf
.csv
.json
.html
```

The AI reads the uploaded file and answers questions based on its content.

---

# 💬 Persistent Chat History

NEXUS automatically saves conversations in:

```
nexus_chat_history.json
```

Users can:

- Load previous chats
- Continue conversations
- Delete sessions
- Start new chats

---

# 🤖 Available AI Models

Users can switch between powerful LLM models provided by **Groq**:

```
llama-3.3-70b-versatile
llama-3.1-8b-instant
mixtral-8x7b-32768
gemma2-9b-it
```

---

# 🎨 User Interface

The application includes a modern UI with:

- Futuristic grid background
- Animated chat bubbles
- Mode indicators
- Chat session cards
- Clean sidebar controls
- File upload interface

---

# 🏗️ Project Structure

```
NEXUS-AI/
│
├── app.py
├── nexus_chat_history.json
├── README.md
```

### Description

| File | Description |
|-----|-------------|
| `app.py` | Main Streamlit application |
| `nexus_chat_history.json` | Stores chat history |
| `README.md` | Project documentation |

---

# ⚙️ Installation

## 1️⃣ Clone the Repository

```bash
git clone https://github.com/yourusername/nexus-ai-assistant.git
cd nexus-ai-assistant
```

---

## 2️⃣ Install Dependencies

```bash
pip install streamlit groq pdfplumber PyPDF2
```

---

## 3️⃣ Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

---

# 🔑 API Key Setup

You need a **Groq API Key**.

Get it from:

```
https://console.groq.com
```

Then enter your API key inside the **sidebar input field**.

Example:

```
gsk_xxxxxxxxxxxxxxxxxxxxxx
```

---

# 📊 Example Queries

### Medical Questions

```
What are the symptoms of diabetes?
```

### Coding Questions

```
Explain this Python code
```

### Document Summarization

Upload a document and ask:

```
Summarize this document
```

### General AI

```
Explain quantum computing in simple terms
```

---

# 🛠️ Technologies Used

- Python
- Streamlit
- Groq API
- Large Language Models
- PDF parsing libraries

---

# 🔮 Future Improvements

Possible enhancements:

- Voice assistant support
- Image analysis
- Retrieval Augmented Generation (RAG)
- Database integration
- Authentication system
- Cloud deployment

---

# ⚠️ Medical Disclaimer

The **Medical Assistant mode is for informational purposes only**.

It **does NOT replace professional medical advice, diagnosis, or treatment**.

Always consult a **licensed healthcare provider** for medical decisions.

---

# 👨‍💻 Author

**Challa Teja**  
B.Tech – Computer Science and Engineering (AI & ML)  
Malla Reddy University

---

# ⭐ Support

If you like this project:

⭐ Star the repository  
🍴 Fork the project  
📢 Share with others

---

# 📜 License

This project is open-source and available under the **MIT License**.
