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

### 1. Run the Extraction Pipeline

Place your target documents in `data/input/` and run the module using `uv run`:

```bash
uv run extractor.py
```

### 2. Example Code (`extractor.py`)

```python
from docling.datamodel.base_models import InputFormat
from docling.datamodel.pipeline_options import PdfPipelineOptions
from docling.document_converter import DocumentConverter, PdfFormatOption
from langchain_docling import DoclingLoader
from langchain_docling.loader import ExportType


def load_document(file_path: str, do_ocr: bool = True):
    # Configure Docling PDF pipeline options
    pipeline_options = PdfPipelineOptions(do_ocr=do_ocr)
    converter = DocumentConverter(
        format_options={
            InputFormat.PDF: PdfFormatOption(pipeline_options=pipeline_options)
        }
    )

    # Load via LangChain DoclingLoader
    loader = DoclingLoader(
        file_path=file_path,
        converter=converter,
        export_type=ExportType.MARKDOWN,  # Or ExportType.DOC_CHUNKS
    )
    return loader.load()


def main():
    docs = load_document("data/input/2408.09869v5.pdf")
    #print(docs[0].page_content[:500])
    for doc in docs:
        print(doc.page_content[:500])  # Print the first 500 characters of each document
        print("-" * 80)  # Separator between documents

if __name__ == "__main__":
    main()
```

---

## ⚙️ Configuration Options

| Parameter | Default | Description |
| :--- | :--- | :--- |
| `export_type` | `ExportType.DOC_CHUNKS` | Choose `MARKDOWN` for full-doc text or `DOC_CHUNKS` for RAG-ready chunks. |
| `do_ocr` | `True` | Enables OCR processing for scanned documents and embedded images. |
| `table_mode` | `"accurate"` | Controls table structure extraction precision (`"fast"` vs `"accurate"`). |

---

## 🧪 Development

- **Add a new package:** `uv add <package-name>`
- **Run tests:** `uv run pytest`
- **Format & lint:** `uv run ruff check . --fix`

---

## 📄 License

Distributed under the MIT License. See `LICENSE` for more information.