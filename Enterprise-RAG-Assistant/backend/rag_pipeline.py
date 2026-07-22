from backend.loader import load_documents
from backend.splitter import split_documents
from backend.embeddings import load_embedding_model
from backend.query_expander import expand_query
from backend.query_classifier import is_comparison_query
from backend.multi_document import retrieve_all_documents
from backend.vectorstore import create_vector_store
from backend.retriever import (
    create_retriever,
    retrieve_documents,
)
from backend.llm import generate_answer


def process_documents(uploaded_files):
    """
    Process uploaded documents and build the RAG pipeline.
    """

    # Step 1 - Load Documents
    documents = load_documents(uploaded_files)

    # Step 2 - Split Documents
    chunks = split_documents(documents)

    # Step 3 - Load Embedding Model
    embedding_model = load_embedding_model()

    # Step 4 - Create Vector Store
    vector_db = create_vector_store(
        chunks,
        embedding_model
    )

    # Step 5 - Create Retriever
    retriever = create_retriever(vector_db)

    return {
        "documents": documents,
        "chunks": chunks,
        "vector_db": vector_db,
        "retriever": retriever
    }


def answer_question(
    retriever,
    question,
    chat_history
):
    """
    Retrieve relevant chunks and generate answer.
    """

    # -----------------------------------------
    # Expand Query
    # -----------------------------------------

    expanded_question = expand_query(question)

    print("\n======================================")
    print("ORIGINAL QUESTION")
    print(question)

    print("\nEXPANDED QUESTION")
    print(expanded_question)
    print("======================================")

    # -----------------------------------------
    # Detect Comparison Query
    # -----------------------------------------

    comparison_query = is_comparison_query(question)

    if comparison_query:
        print("\nCOMPARISON QUERY DETECTED\n")
    else:
        print("\nNORMAL QUERY DETECTED\n")

    # -----------------------------------------
    # Retrieve Documents
    # -----------------------------------------

    retrieved_docs = retrieve_documents(
        retriever,
        expanded_question
    )

    # -----------------------------------------
    # Multi-document Retrieval
    # -----------------------------------------

    if comparison_query:

        retrieved_docs = retrieve_all_documents(
            retrieved_docs
        )

    # -----------------------------------------
    # Debug
    # -----------------------------------------

    print("\n======================================")
    print("RETRIEVED DOCUMENTS")
    print("======================================")

    for i, doc in enumerate(retrieved_docs, 1):

        print(f"\n----- Chunk {i} -----\n")

        print("Metadata:")
        print(doc.metadata)

        print("\nContent:")
        print(doc.page_content)

    print("\n======================================")

    # -----------------------------------------
    # Create Context
    # -----------------------------------------

    context = ""

    used_files = []

    for doc in retrieved_docs:

        source = doc.metadata.get(
            "source",
            "Unknown"
        )

        filename = source.split("\\")[-1].split("/")[-1]

        if filename not in used_files:
            used_files.append(filename)

        context += f"\n[{filename}]\n"
        context += doc.page_content
        context += "\n\n"

    print("\n======================================")
    print("FILES USED")
    print(used_files)
    print("======================================")

    # -----------------------------------------
    # Generate Answer
    # -----------------------------------------

    answer = generate_answer(
        context=context,
        question=question,
        chat_history=chat_history
    )

    return answer, retrieved_docs