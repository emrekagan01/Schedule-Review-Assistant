from __future__ import annotations

from pathlib import Path

from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyPDFDirectoryLoader
from langchain_community.vectorstores import Chroma
from langchain_openai import OpenAIEmbeddings
from rich import print

from utils.config import get_settings



def main() -> None:
    settings = get_settings()
    knowledge_dir = settings.knowledge_dir

    pdfs = list(Path(knowledge_dir).glob("*.pdf"))
    if not pdfs:
        raise FileNotFoundError(
            "No PDFs found in data/knowledge_base/. Add your DCMA / planning guide PDFs first."
        )

    print(f"[bold cyan]Loading {len(pdfs)} knowledge-base PDF(s)...[/bold cyan]")
    loader = PyPDFDirectoryLoader(str(knowledge_dir))
    docs = loader.load()

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=settings.chunk_size,
        chunk_overlap=settings.chunk_overlap,
    )
    splits = text_splitter.split_documents(docs)

    print(f"[bold cyan]Creating {len(splits)} chunks...[/bold cyan]")

    vectorstore_dir = settings.vectorstore_dir
    vectorstore_dir.mkdir(parents=True, exist_ok=True)

    _ = Chroma.from_documents(
        documents=splits,
        embedding=OpenAIEmbeddings(model=settings.embedding_model),
        collection_name=settings.collection_name,
        persist_directory=str(vectorstore_dir),
    )

    print("[bold green]Vector store built successfully.[/bold green]")
    print(f"[green]Stored at: {vectorstore_dir}[/green]")


if __name__ == "__main__":
    main()
