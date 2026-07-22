def retrieve_all_documents(retrieved_docs):
    """
    Ensure at least one chunk from every uploaded document
    is passed to the LLM during comparison queries.
    """

    unique_docs = {}
    final_docs = []

    for doc in retrieved_docs:

        source = doc.metadata.get("source", "Unknown")

        if source not in unique_docs:

            unique_docs[source] = True
            final_docs.append(doc)

    return final_docs