import fitz
import asyncio

from Config import neo4j_uri, neo4j_user, neo4j_pass, api_key

from graphiti_core import Graphiti
from graphiti_core.llm_client import OpenAIClient


pdf_path = "Docs/custom.pdf"

#load pdf
def extract_text_from_pdf(path):
    doc = fitz.open(path)
    full_text = ""

    for page in doc:
        text = page.get_text()
        full_text += text+"\n"

    return full_text

#text chunking
def chunk_text(text, chunk_size = 1000, overlap=200):
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end]
        chunks.append(chunk)
        start += chunk_size - overlap
    return chunks

#main graph pipeline
async def main():
    #extract pdf text
    text = extract_text_from_pdf(pdf_path)
    print(f"Extracted text length: {len(text)}")
    #chunking
    chunks = chunk_text(text)
    print(f"Total chunks: {len(chunks)}")
    #initialize graphiti
    client = OpenAIClient(
        api_key
    )

    graphiti = Graphiti(
        uri=neo4j_uri,
        user=neo4j_user,
        password=neo4j_pass,
        llm_client=client
    )
    #build graph from chunks
    for idx, chunk in enumerate(chunks):
        print(f"Processing chunk {idx+1}")
        await graphiti.add_episode(
            name=f"PDF Chunk {idx + 1}",
            episode_body=chunk,
            source_description="Custom PDF Document"
        )
    print("Knowledge Graph Ingestion Completed")

if __name__ == "__main__":
    asyncio.run(main())