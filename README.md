# RAG_project

### Retrieval-Augmented Generation (RAG) using Ollama, Gemma 2:2B and FAISS

An AI-powered document question-answering project that combines Large Language Models (LLMs) with Retrieval-Augmented Generation (RAG) to provide context-aware answers based on user-provided information.

## 📌 Project Overview

This repository contains two implementations of Retrieval-Augmented Generation (RAG), demonstrating how LLMs can retrieve relevant information from external knowledge sources before generating responses.

Instead of relying entirely on the model's pre-trained knowledge, these projects use provided data and documents as reference material to generate more relevant and context-specific answers.

### Project 1: Data-Based RAG

A RAG-based question-answering system powered by **Ollama and Gemma 2:2B**.

- Uses provided data as its knowledge source.
- Retrieves relevant information to answer user queries.
- Uses a locally running Gemma 2:2B model through Ollama.
- Generates answers based on the available context.

### Project 2: Research Paper Question Answering

A document-based RAG implementation using the research paper **"Attention Is All You Need"** as its knowledge source.

- Processes the uploaded research paper.
- Uses FAISS for efficient vector similarity search.
- Retrieves relevant information from the document.
- Uses an LLM to generate answers based on retrieved content.
- Allows users to ask questions related to the research paper.

## ⚙️ Technologies Used

| Technology                | Purpose                                   |
| ------------------------- | ----------------------------------------- |
| Python                    | Core programming language                 |
| Ollama                    | Local LLM execution                       |
| Gemma 2:2B                | Language model for answer generation      |
| FAISS                     | Vector storage and similarity search      |
| RAG                       | Context-aware question answering          |
| Attention Is All You Need | Research paper used as a knowledge source |

## 🧠 Understanding the RAG Architecture

Retrieval-Augmented Generation combines information retrieval with text generation.

The typical RAG pipeline consists of four major stages:

1. **Document Loading:** Collecting and extracting information from the provided data or documents.
2. **Text Splitting (Chunking):** Dividing large documents into smaller, manageable text segments.
3. **Embedding and Indexing:** Converting text chunks into vector representations and storing them in a searchable vector index such as FAISS.
4. **Retrieval and Generation:** Finding relevant chunks for a user's query and providing them as context to the LLM to generate an answer.

### RAG Workflow

```text
       User Documents / Data
                |
                v
        Document Loading
                |
                v
          Text Chunking
                |
                v
       Embedding Generation
                |
                v
          FAISS Index
                |
                |
       User Question
                |
                v
       Query Embedding
                |
                v
       Similarity Search
                |
                v
      Relevant Information
                |
                v
       Ollama / Gemma 2:2B
                |
                v
         Generated Answer
```

*Note: This illustrates the standard RAG workflow. Actual implementation details may vary between the two projects.*

## 🚀 Key Features

- **Local LLM Integration:** Uses Ollama to run the Gemma 2:2B model locally.
- **Document-Based Question Answering:** Answers questions using information from provided documents.
- **Vector Similarity Search:** Uses FAISS to retrieve relevant document information.
- **Context-Aware Responses:** Supplies retrieved information to the language model before generating answers.
- **Research Paper Exploration:** Enables interactive question answering based on the "Attention Is All You Need" research paper.
- **Practical RAG Implementation:** Demonstrates how retrieval and generation can work together.

## 📖 Research Paper

The second implementation uses the research paper:

**Attention Is All You Need (2017)**

Authors: Ashish Vaswani et al.

The paper introduces the Transformer architecture, which relies on attention mechanisms rather than traditional recurrent or convolutional sequence-processing architectures.

The document serves as the knowledge source for the RAG-based question-answering system.

## 🛠️ Installation and Setup

### Prerequisites

- Python 3.x
- Ollama installed on your system
- Git
- Gemma 2:2B model downloaded through Ollama

### 1. Clone the Repository

```bash
git clone https://github.com/TEJAS-1403/RAG_project.git
```

```bash
cd RAG_project
```

### 2. Install Ollama

Download and install Ollama from:

[https://ollama.com/](https://ollama.com/)

### 3. Download the Gemma 2:2B Model

```bash
ollama pull gemma2:2b
```

### 4. Start Ollama

```bash
ollama serve
```

### 5. Install Python Dependencies

If a `requirements.txt` file is available:

```bash
pip install -r requirements.txt
```

Otherwise, install the dependencies specified by the individual project scripts.

### 6. Run the Project

Navigate to the respective project directory and execute its main Python script.

```bash
python main.py
```

*Replace `main.py` with the actual entry-point filename of your project.*

## 🎯 Learning Outcomes

Through these implementations, the project explores:

- Understanding Retrieval-Augmented Generation.
- Working with locally hosted Large Language Models.
- Understanding the role of vector databases in semantic retrieval.
- Implementing document-based question answering.
- Exploring the integration of FAISS with LLM applications.
- Understanding how external knowledge sources can improve the relevance of LLM responses.

## 🔮 Future Improvements

- Support for multiple document formats.
- Multiple document upload and processing.
- Improved document retrieval and ranking.
- Chat history and conversational memory.
- Source citations for generated answers.
- Web-based user interface.
- Support for additional local and cloud-based LLMs.

## 👨‍💻 Author

**Tejas Samore**

B.Tech Computer Science and Engineering (AI & ML)

GitHub: [https://github.com/TEJAS-1403]

---

⭐ If you find this project interesting, consider giving the repository a star!

**Note:** This project is developed for learning and experimentation with Retrieval-Augmented Generation, Large Language Models, and vector-based information retrieval.
