# RAG PDF Assistant

A Retrieval-Augmented Generation (RAG) project that extracts text from
PDF documents, chunks and embeds the text, stores it in ChromaDB, and uses
Ollama to answer questions from the retrieved context.

The project is implemented as a set of small Python modules. Its working
command-line chat application is [main_langchain.py](main_langchain.py).
The [main_langgraph.py](main_langgraph.py) file contains an initial LangGraph
state and model setup, but does not yet define or run a graph.

## Features

- Reads PDF files directly from `documents/`
- Extracts text and page counts with `pypdf`
- Splits text into 400-token chunks with 20-token overlap
- Uses Ollama embeddings and a persistent local ChromaDB collection
- Retrieves the five most relevant chunks for a user query
- Sends the retrieved context and question to a local chat model
- Provides an interactive command-line chat session
- Includes basic examples for PDF extraction and character/token chunking

## How it works

```text
PDF files
  -> PDF text extraction
  -> recursive token-based chunking
  -> Ollama embeddings
  -> ChromaDB persistence
  -> semantic similarity retrieval
  -> Ollama chat completion
```

### Ingestion pipeline

1. [text_extraction.py](text_extraction.py) reads every PDF in `documents/`.
2. [chunking.py](chunking.py) uses `RecursiveCharacterTextSplitter` with the
   `cl100k_base` tokenizer and a 400-token chunk size.
3. [embedding.py](embedding.py) creates a vector for each chunk with
   `embeddinggemma:latest`.
4. [database.py](database.py) stores chunks and metadata in the persistent
   `pdf_documents` ChromaDB collection.

### Query pipeline

1. [main_langchain.py](main_langchain.py) takes a question from the terminal.
2. [embedding.py](embedding.py) configuration is used to create the embedding
   model instance in the chat script.
3. [retrieval.py](retrieval.py) converts the question and finds five similar
   chunks in ChromaDB.
4. [main_langchain.py](main_langchain.py) combines the retrieved documents and
   sends the context and question to `qwen3:4b`.

## Project structure

| Path | Purpose |
| --- | --- |
| [main_langchain.py](main_langchain.py) | Working command-line RAG chat application |
| [main_langgraph.py](main_langgraph.py) | Experimental LangGraph setup; graph implementation is not complete |
| [ingestion.py](ingestion.py) | Runs extraction, chunking, embedding, and database creation |
| [text_extraction.py](text_extraction.py) | Extracts text and page count from PDFs |
| [chunking.py](chunking.py) | Creates overlapping token-aware text chunks |
| [embedding.py](embedding.py) | Generates chunk embeddings with Ollama |
| [database.py](database.py) | Initializes ChromaDB and stores or updates chunks |
| [retrieval.py](retrieval.py) | Checks the collection and queries similar chunks |
| [basic/](basic/) | Learning examples for extraction and chunking |
| [documents/](documents/) | Source PDF documents |
| [chroma_db/](chroma_db/) | Persistent local ChromaDB data |

## Requirements

- Windows with PowerShell
- Python 3.10 or newer
- Ollama installed and available locally
- The following Python packages:
  - `pypdf`
  - `langchain-ollama`
  - `langchain-text-splitters`
  - `tiktoken`
  - `chromadb`
  - `pydantic` (used by the LangGraph prototype)

## Windows setup

From the repository directory, create and activate a virtual environment:

```powershell
cd C:\Users\yashp\Documents\RAG

py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks virtual environment activation, allow scripts for the
current process:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

Install the Python dependencies:

```powershell
python -m pip install --upgrade pip
python -m pip install pypdf chromadb langchain-ollama langchain-text-splitters tiktoken pydantic
```

Pull the models used by the chat application:

```powershell
ollama pull embeddinggemma:latest
ollama pull qwen3:4b
```

Start the Ollama server in a separate terminal:

```powershell
ollama serve
```

The embedding and chat models use the local Ollama endpoint
`http://127.0.0.1:11434`.

## Add source documents

Place PDF files directly in [documents/](documents/). The repository currently
contains these example PDFs:

- `BRUCELLOSIS IN ANIMALS.pdf`
- `Cushing.pdf`
- `Dermatophytosis in Animals.pdf`
- `Dourine Act.pdf`

The extractor is limited to searchable, text-based PDFs. Scanned or image-only
pages require OCR before they can be indexed.

## Run the application

Activate the environment and start the command-line chat:

```powershell
.\.venv\Scripts\Activate.ps1
python main_langchain.py
```

The script checks for the `pdf_documents` collection in `chroma_db/`.

- If no chunks are stored, it automatically runs the ingestion pipeline.
- If the collection already contains data, it connects to the existing database
  and starts the chat.

Example session:

```text
user: What are the symptoms mentioned in the documents?
AI: ...
user: end
```

Type `end` to stop the application.

## Run ingestion separately

To index PDFs without starting chat mode:

```powershell
python -c "import ingestion; ingestion.ingestion()"
```

Or run the text ingestion entry point:

```powershell
python ingestion.py
```

Note: [ingestion.py](ingestion.py) has a pipeline function but no
`if __name__ == "__main__"` block, so invoking it directly only defines and
imports the modules; use the `python -c` form for a standalone indexing run.

During ingestion:

- ChromaDB data is stored under [chroma_db/](chroma_db/)
- The collection is named `pdf_documents`
- Chunk IDs are numeric strings starting from `1`
- Existing chunk IDs are updated with `upsert`
- The source filename is stored as the `source` metadata field

Re-indexing after changing the source files is recommended, while preserving
the existing database if ChromaDB contains extra chunks from an earlier, larger
document set.

## Configuration

| Setting | Current value | Location |
| --- | --- | --- |
| Chunk size | 400 tokens | [chunking.py](chunking.py) |
| Chunk overlap | 20 tokens | [chunking.py](chunking.py) |
| Tokenizer | `cl100k_base` | [chunking.py](chunking.py) |
| Embedding model | `embeddinggemma:latest` | [embedding.py](embedding.py) |
| Chat model | `qwen3:4b` | [main_langchain.py](main_langchain.py) |
| Retrieval count | 5 chunks | [retrieval.py](retrieval.py) |
| ChromaDB collection | `pdf_documents` | [database.py](database.py), [retrieval.py](retrieval.py) |
| Persistent database path | `chroma_db/` | [database.py](database.py), [retrieval.py](retrieval.py) |

## Learning examples

The [basic/](basic/) directory contains standalone examples:

- `text-extraction_pdf.py` - extracts text from one PDF
- `chunking.py` - demonstrates character and token chunking
- `chunking_mulitple_pdf.py` - extracts and token-chunks every PDF

These files are learning references; the top-level modules provide the reusable
application pipeline.

## Troubleshooting

### Ollama connection refused

Make sure the Ollama server is running:

```powershell
ollama serve
```

Confirm that both required models are available:

```powershell
ollama list
ollama pull embeddinggemma:latest
ollama pull qwen3:4b
```

### Module not found

Activate the virtual environment and install the package reported by Python:

```powershell
.\.venv\Scripts\Activate.ps1
python -m pip install <package-name>
```

### No PDFs are found

Confirm that PDFs are located directly inside [documents/](documents/) and use
a `.pdf` file extension.

### Search returns no useful documents

Re-run ingestion to recreate the collection, and verify that the PDF contains
an embedded text layer rather than only scanned page images.

### PDF text is incomplete

Some PDFs may be encrypted, corrupted, scanned, or lack a readable text layer.
OCR can be used to prepare text-bearing PDFs before adding them to the project.

## Limitations and future work

- The chat loop is in [main_langchain.py](main_langchain.py); a LangGraph chat
  graph is not implemented yet.
- There is no web or API interface.
- Answers are not given source citations in the terminal response.
- Page numbers are extracted but are not currently stored as chunk metadata.
- The ingestion script does not delete stale chunks that may remain after
  re-indexing from a smaller document set.
- There is no `requirements.txt`, lock file, or automated test suite yet.
