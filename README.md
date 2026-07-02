# 🎥 AI Tutorial to Project Studio

Transform technical YouTube tutorials into structured learning content and hands-on software project ideas using **LangChain**, **Mistral AI**, **ChromaDB**, and **Streamlit**.

---

## 📌 Overview

**AI Tutorial to Project Studio** is an AI-powered educational application that helps learners convert YouTube tutorials into actionable learning resources.

Simply paste a YouTube video link, and the application will:

* 📺 Extract the video's transcript.
* 🧠 Identify and explain the key concepts.
* 📚 Generate definitions, advantages, real-world applications, subtopics, and important technical terms.
* 💻 Create practical software project ideas based on the extracted concepts.
* 🎯 Help learners bridge the gap between theory and real-world implementation.

---

## ✨ Features

* 🎥 Analyze any public YouTube video.
* 📝 Automatic transcript extraction.
* 🧠 AI-powered concept extraction.
* 📖 Beginner-friendly explanations.
* 📚 Concept definitions and technical terminology.
* 🌍 Real-world applications of each concept.
* 💡 AI-generated software project ideas.
* 🛠️ Recommended technology stack for every project.
* 🗺️ Step-by-step development roadmap.
* ❓ Technical interview questions.
* 🚀 Suggested next learning topics.
* 🌐 Interactive Streamlit user interface.

---

## 🛠️ Tech Stack

| Category               | Technology                        |
| ---------------------- | --------------------------------- |
| Programming Language   | Python                            |
| UI Framework           | Streamlit                         |
| LLM Framework          | LangChain                         |
| Language Model         | Mistral AI (`mistral-small-2506`) |
| Embedding Model        | Mistral AI Embeddings             |
| Vector Database        | ChromaDB                          |
| Document Loader        | YouTube Loader                    |
| Text Splitter          | Recursive Character Text Splitter |
| Environment Management | python-dotenv                     |

---

## 📁 Project Structure

```text
AI-Tutorial-to-Project-Studio/
│
├── app.py                 # AI processing pipeline
├── main.py                # Streamlit UI
├── chroma_db/             # Chroma vector database
├── .env                   # Environment variables
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/<your-username>/AI-Tutorial-to-Project-Studio.git

cd AI-Tutorial-to-Project-Studio
```

---

### 2. Create a Virtual Environment

#### Windows

```bash
python -m venv venv

venv\Scripts\activate
```

#### Linux / macOS

```bash
python3 -m venv venv

source venv/bin/activate
```

---

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file in the project root.

```env
MISTRAL_API_KEY=your_api_key_here
```

---

## ▶️ Run the Application

Start the Streamlit application.

```bash
streamlit run main.py
```

The application will open in your default browser.

---

## 🚀 How It Works

```text
User enters YouTube URL
            │
            ▼
Transcript Extraction
            │
            ▼
Document Chunking
            │
            ▼
Generate Embeddings
            │
            ▼
Store in ChromaDB
            │
            ▼
Concept Extraction using Mistral AI
            │
            ▼
Generate Structured Learning Content
            │
            ▼
Generate Practical Software Projects
            │
            ▼
Display Results in Streamlit
```

---

## 📖 Output Generated

### 📚 Learning Content

For every video, the application extracts:

* Concept Name
* Explanation
* Definition
* Advantages
* Real-World Applications
* Subtopics
* Important Technical Terms
* Overall Summary

---

### 💻 Software Projects

The application also generates practical software projects containing:

* Project Title
* Difficulty Level
* Project Overview
* Learning Objectives
* Concepts Used
* Features
* Recommended Tech Stack
* Development Roadmap
* Real-World Applications
* Possible Enhancements
* Technical Interview Questions
* Next Topics to Learn

---

## 📸 User Interface

The Streamlit interface allows users to:

* Paste a YouTube video URL.
* Click **Analyze Video**.
* Wait for AI processing.
* View structured learning content and software project recommendations.

---

## 🎯 Use Cases

* 👨‍🎓 Students learning new technologies.
* 👨‍💻 Software developers.
* 🎓 Coding bootcamps.
* 📚 Technical educators.
* 📺 YouTube learners.
* 🚀 Self-paced learners preparing for interviews.

---

## 🔮 Future Enhancements

* Support YouTube playlists.
* Chat with the analyzed video using Retrieval-Augmented Generation (RAG).
* Export results as PDF or Markdown.
* Download generated learning notes.
* Save analysis history.
* Multi-language support.
* Generate quizzes from the video.
* AI-generated project source code.
* Learning progress dashboard.

---

## 🤝 Contributing

Contributions are welcome!

1. Fork the repository.
2. Create a feature branch.

```bash
git checkout -b feature-name
```

3. Commit your changes.

```bash
git commit -m "Add new feature"
```

4. Push the branch.

```bash
git push origin feature-name
```

5. Open a Pull Request.

---

## 📜 License

This project is licensed under the MIT License.

---

## 👨‍💻 Author

Developed as an AI-powered educational platform that transforms technical YouTube tutorials into structured learning material and practical software projects, making it easier for learners to understand concepts and apply them through real-world development.
