# 🎥 YouTube Learning Assistant

An AI-powered learning assistant that transforms technical YouTube videos into structured learning resources and hands-on software project ideas using **LangChain**, **Mistral AI**, **ChromaDB**, and **Streamlit**.

## 🚀 Overview

Learning from long technical videos can be time-consuming. This project automates the learning process by:

* Extracting the transcript from a YouTube video.
* Identifying and explaining the major concepts discussed.
* Generating definitions, advantages, applications, subtopics, and important technical terms.
* Creating practical software project ideas based on the extracted concepts.
* Helping learners move from theory to implementation.

---

## ✨ Features

* 📺 Analyze any public YouTube video using its URL.
* 📝 Automatic transcript extraction.
* 🧠 AI-powered concept extraction.
* 📚 Beginner-friendly explanations and definitions.
* 💡 Real-world applications for each concept.
* 🏗️ AI-generated software project ideas.
* 🛣️ Project development roadmap.
* 💻 Recommended technology stack.
* ❓ Technical interview questions.
* 📖 Suggested next topics to learn.
* 🌐 Simple Streamlit-based user interface.

---

## 🛠️ Tech Stack

### Frontend

* Streamlit

### Backend

* Python

### AI Framework

* LangChain

### Language Model

* Mistral AI (`mistral-small-2506`)

### Embeddings

* Mistral AI Embeddings

### Vector Database

* ChromaDB

### Document Loader

* LangChain YouTube Loader

### Text Processing

* Recursive Character Text Splitter

---

## 📂 Project Structure

```text
youtube-learning-assistant/
│
├── app.py                 # Main AI pipeline
├── main.py                # Streamlit UI
├── chroma_db/             # Chroma vector database
├── .env                   # API Keys
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone <repository-url>
cd youtube-learning-assistant
```

### 2. Create a Virtual Environment

**Windows**

```bash
python -m venv venv
venv\Scripts\activate
```

**Linux / macOS**

```bash
python3 -m venv venv
source venv/bin/activate
```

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

## ▶️ Running the Application

Start the Streamlit application:

```bash
streamlit run main.py
```

The application will open automatically in your browser.

---

## 📋 Workflow

```text
YouTube URL
      │
      ▼
Transcript Extraction
      │
      ▼
Text Chunking
      │
      ▼
Embedding Generation
      │
      ▼
Chroma Vector Database
      │
      ▼
Concept Extraction
      │
      ▼
Structured Learning Content
      │
      ▼
Project Idea Generation
      │
      ▼
Results Displayed in Streamlit
```

---

## 📖 Generated Learning Content

For every analyzed video, the application extracts:

* Concept Name
* Explanation
* Definition
* Advantages
* Real-World Applications
* Subtopics
* Important Technical Terms
* Overall Video Summary

---

## 💻 Generated Project Details

The assistant generates practical software projects that include:

* Project Title
* Difficulty Level
* Project Overview
* Learning Objectives
* Concepts Covered
* Features
* Recommended Tech Stack
* Development Roadmap
* Real-World Applications
* Possible Enhancements
* Technical Interview Questions
* Next Topics to Learn

---

## 🎯 Use Cases

* Students learning software development.
* Developers exploring new technologies.
* Technical educators.
* Content creators.
* Self-learners.
* Coding bootcamp participants.

---

## 📌 Future Improvements

* Support playlists and multiple videos.
* Chat with the analyzed video using Retrieval-Augmented Generation (RAG).
* Export results as PDF or Markdown.
* Store analysis history.
* Multi-language support.
* Voice-based interaction.
* Project code generation.
* Learning progress dashboard.

---

## 🤝 Contributing

Contributions are welcome.

1. Fork the repository.
2. Create a new feature branch.
3. Commit your changes.
4. Push the branch.
5. Open a Pull Request.

---

## 📄 License

This project is licensed under the MIT License.

---

## 👨‍💻 Author

Developed as an AI-powered educational tool to help learners convert technical YouTube videos into structured knowledge and practical software projects.
