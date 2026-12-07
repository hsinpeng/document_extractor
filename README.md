# document_extractor

A fast, modular document parsing and structured extraction pipeline built with [Docling](https://github.com), [LangChain](https://langchain.com), and managed via [uv](https://astral.sh).

`document_extractor` converts complex documents (PDF, DOCX, PPTX, HTML, images) into clean Markdown or layout-aware chunks, enabling downstream LLM structured extraction and Retrieval-Augmented Generation (RAG).

---

## ✨ Features

- **Advanced Layout & Table Parsing:** Uses Docling's layout analysis and table structure recognition (`TableFormer`) to preserve reading order and complex tables.
- **Native LangChain Integration:** Uses `DoclingLoader` to load documents directly into LangChain `Document` objects.
- **Flexible Export Modes:** Supports exporting full documents as Markdown (`ExportType.MARKDOWN`) or hybrid layout-aware chunks (`ExportType.DOC_CHUNKS`).
- **OCR Support:** Built-in OCR toggle for scanned PDFs and images.
- **Fast Environment Management:** Reproducible, lockfile-driven dependency management powered by `uv`.

---

## 📁 Project Structure

```text
document_extractor/
├── data/
│   ├── input/              # Raw input documents (PDF, DOCX, etc.)
│   └── output/             # Extracted Markdown or JSON outputs
├── extractor.py            # Core Docling + LangChain loading logic
├── main.py                 # Simple Entry Point
├── .env.example            # Environment variable template
├── pyproject.toml          # Project dependencies and metadata
├── uv.lock                 # Reproducible dependency lockfile
└── README.md
```

---

## 🚀 Getting Started

### Prerequisites

- Python 3.14+
- [uv](https://astral.sh) installed on your system

### Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd document_extractor
   ```

2. **Install dependencies with `uv`:**
   ```bash
   uv sync
   ```
   *(Optional: If initializing from scratch, set up with `uv init --lib document_extractor` and add dependencies via `uv add langchain-docling langchain-openai pydantic python-dotenv`)*

3. **Configure environment variables:**
   ```bash
   cp .env.example .env
   ```
   Add your LLM API keys (if running downstream structured extraction):
   ```env
   OPENAI_API_KEY=your_api_key_here
   ```

---

## 🛠️ Usage

### Run the sample code (extractor.py)
```bash
uv run extractor.py
```

---

## ⚙️ Configuration Options of the sample code (extractor.py)

| Parameter | Default | Description |
| :--- | :--- | :--- |
| `export_type` | `ExportType.DOC_CHUNKS` | Choose `MARKDOWN` for full-doc text or `DOC_CHUNKS` for RAG-ready chunks. |
| `do_ocr` | `True` | Enables OCR processing for scanned documents and embedded images. |
| `do_table_structure` | `True` | Controls table structure extraction precision (`"FAST"` vs `"ACCURATE"`). |

---

## 🧪 Development

- **Add a new package:** `uv add <package-name>`
- **Run tests:** `uv run pytest`
- **Format & lint:** `uv run ruff check . --fix`

---

## 📄 License

Distributed under the MIT License. See `LICENSE` for more information.