def is_comparison_query(question):
    """
    Detect whether the user is asking to compare documents.
    """

    question = question.lower()

    comparison_words = [
        "compare",
        "comparison",
        "difference",
        "different",
        "vs",
        "versus",
        "all documents",
        "all files",
        "all pdfs",
        "between"
    ]

    return any(word in question for word in comparison_words)