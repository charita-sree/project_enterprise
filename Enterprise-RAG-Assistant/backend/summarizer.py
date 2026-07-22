from backend.llm import generate_answer


def summarize_document(documents):
    """
    Generate a summary of the uploaded document.
    """

    context = ""

    for doc in documents:
        context += doc.page_content + "\n\n"

    question = """
    Summarize the uploaded document in clear bullet points.
    Mention the most important information only.
    """

    summary = generate_answer(
        context=context,
        question="Summarize this document.",
        chat_history=[]
    )

    return summary