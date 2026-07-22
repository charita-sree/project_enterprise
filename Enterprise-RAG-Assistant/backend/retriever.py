def create_retriever(vector_db):
    """
    Create a retriever from the FAISS vector database.
    """

    retriever = vector_db.as_retriever(
        search_type="similarity",
        search_kwargs={
            "k": 8
        }
    )

    return retriever


def retrieve_documents(retriever, question):
    """
    Retrieve the most relevant document chunks.
    """

    retrieved_docs = retriever.invoke(question)

    return retrieved_docs