# RAG-Based Semantic Search

A beginner-friendly Retrieval-Augmented Generation (RAG) project built using Python and Google's Gemini API.

## Features
- Generate document embeddings using Gemini.
- Perform semantic search using cosine similarity.
- Retrieve the most relevant document based on a user query.
- Generate contextual answers using Gemini.

## Technologies Used
- Python
- Google Gemini API
- Google Gen AI SDK
- NumPy

## Installation

Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
cd rag-semantic-search
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## API Key Setup

Set your Gemini API key as an environment variable.

PowerShell:

```powershell
$env:GEMINI_API_KEY="your_api_key"
```

## Run the Project

```bash
python project.py
```

## Author

Gauresh