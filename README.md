# RAG Project

A Retrieval-Augmented Generation (RAG) project for
ingesting PDF documents, converting their text into chunks and embeddings,
and storing those embeddings in a local ChromaDB vector database.

This repository is an implementation-learning project. It currently focuses
on the **document ingestion and indexing** part of RAG. It does not yet include
a chat or retrieval interface.

## What this project does

The ingestion pipeline performs the following steps:

1. Reads every PDF from the `documents/` directory.
2. Extracts text and page count from each PDF.
3. Splits the extracted text into overlapping chunks.
4. Converts each chunk into an embedding with Ollama.
5. Stores the text, metadata, and embedding in ChromaDB.

The main flow is in [ingestion.py](ingestion.py):

```text
PDF files
  -> text extraction
  -> text chunking
  -> embedding generation
  -> ChromaDB storage
```

## Project structure

| File or directory | Purpose |
| --- | --- |
| [ingestion.py](ingestion.py) | Runs the complete ingestion pipeline |
| [text_extraction.py](text_extraction.py) | Reads PDFs with `pypdf` |
| [chunking.py](chunking.py) | Creates overlapping text chunks |
| [embedding.py](embedding.py) | Generates embeddings using Ollama |
| [database.py](database.py) | Creates and updates the ChromaDB collection |
| [documents/](documents/) | Place source PDF files here |
| [chroma_db/](chroma_db/) | Local persistent vector database |
| [basic/](basic/) | Small examples used while learning extraction and chunking |

## What I learned

Building this project introduced the following RAG concepts:

- **PDF ingestion:** loading PDF files and extracting readable text.
- **Chunking:** splitting long documents into smaller units that fit embedding
  and retrieval workflows.
- **Chunk overlap:** preserving context that may appear across a chunk
  boundary.
- **Token-aware splitting:** using the `cl100k_base` encoding instead of
  splitting only by character count.
- **Embeddings:** converting text into numerical vectors that represent
  semantic meaning.
- **Vector storage:** keeping documents and embeddings in ChromaDB.
- **Semantic retrieval foundations:** storing each chunk with source metadata
  so the original document can be identified later.
- **Local AI infrastructure:** running an embedding model with Ollama instead
  of sending documents to an external API.
- **Modular Python design:** separating extraction, chunking, embedding, and
  database responsibilities into individual modules.
- **Environment management:** using a virtual environment to keep project
  dependencies isolated.

## Requirements

- Windows with PowerShell
- Python 3.10 or newer
- [Ollama](https://ollama.com/) installed and running
- Enough disk space for Ollama and ChromaDB data

The Python code uses:

- `pypdf`
- `langchain-text-splitters`
- `langchain-ollama`
- `chromadb`

## Setup on Windows

Open PowerShell in the project directory and create a virtual environment:

```powershell
cd C:\Users\yashp\Documents\RAG

py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks script activation, allow scripts for the current process:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

Install the required packages:

```powershell
python -m pip install --upgrade pip
python -m pip install pypdf langchain-text-splitters langchain-ollama chromadb
```

Install and run Ollama:

```powershell
ollama pull embeddinggemma:latest
ollama serve
```

Keep the Ollama server running in that terminal. Open a second PowerShell
terminal for the Python pipeline.

## Add documents

Create the `documents/` folder if it does not already exist and place your PDF
files inside it:

```text
RAG/
├── documents/
│   ├── document-one.pdf
│   └── document-two.pdf
└── ingestion.py
```

The extractor processes only files whose names end in `.pdf`. Encrypted PDFs,
image-only PDFs, or PDFs without an embedded text layer may produce incomplete
text.

## Run ingestion

From the project directory:

```powershell
.\.venv\Scripts\Activate.ps1
python ingestion.py
```

The vector database is stored persistently in [chroma_db/](chroma_db/).
Running ingestion again replaces existing chunk IDs with newly generated data,
so rerunning the pipeline refreshes the collection.

## Current configuration

- Chunk size: 400 tokens
- Chunk overlap: 20 tokens
- Embedding model: `embeddinggemma:latest`
- Ollama URL: `http://127.0.0.1:11434`
- ChromaDB collection: `pdf_documents`

These values can be adjusted in [chunking.py](chunking.py),
[embedding.py](embedding.py), and [database.py](database.py).

## Troubleshooting

### Ollama connection refused

Make sure Ollama is running:

```powershell
ollama serve
```

Verify that the embedding model is installed:

```powershell
ollama list
ollama pull embeddinggemma:latest
```

### Module not found

Confirm that the virtual environment is activated and install the missing
Python package. For example:

```powershell
python -m pip install pypdf
```

### No PDFs are processed

Confirm that PDFs are directly inside `documents/` and that their file
extensions are `.pdf`.

### PDF text is empty

The PDF may be a scan rather than a searchable text PDF. OCR software would be
required to extract text before using this pipeline.

## Next steps

The next stage of this project can be to:

- Add a retrieval function that searches ChromaDB with a user query.
- Convert the query into an Ollama embedding.
- Retrieve the most relevant document chunks.
- Send the retrieved context and question to a chat model.
- Build a command-line or web interface for asking questions.
- Add duplicate detection and source page metadata.

