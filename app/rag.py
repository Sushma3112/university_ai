import faiss
from sentence_transformers import SentenceTransformer
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter


def ask_question(question: str):

    # Load model only when RAG is requested
    embedding_model = SentenceTransformer(
        "all-MiniLM-L6-v2"
    )

    loader = TextLoader(
        "data/university.txt",
        encoding="utf-8"
    )

    documents = loader.load()

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )

    chunks = splitter.split_documents(documents)

    texts = [
        chunk.page_content
        for chunk in chunks
    ]

    embeddings = embedding_model.encode(
        texts,
        convert_to_numpy=True
    )

    dimension = embeddings.shape[1]

    index = faiss.IndexFlatL2(dimension)
    index.add(embeddings)

    query_embedding = embedding_model.encode(
        [question],
        convert_to_numpy=True
    )

    distances, indices = index.search(
        query_embedding,
        k=3
    )

    relevant_chunks = []

    for i in indices[0]:
        if i < len(texts):
            relevant_chunks.append(texts[i])

    context = "\n\n".join(relevant_chunks)

    return (
        "Based on the university information:\n\n"
        + context
    )