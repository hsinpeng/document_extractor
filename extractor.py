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