def expand_query(question: str) -> str:
    """
    Expand user queries with related terms to improve retrieval.
    """

    query = question.lower()

    expansions = {
        "10th": "10th class x ssc secondary school cbse school",
        "tenth": "10th class x ssc secondary school cbse school",
        "school": "school cbse secondary class x",
        "cbse": "cbse school secondary class x",
        "ssc": "ssc cbse class x school",

        "12th": "12th intermediate hsc junior college mpc",
        "twelfth": "12th intermediate hsc junior college",
        "inter": "intermediate hsc junior college",
        "intermediate": "12th intermediate hsc junior college",

        "cgpa": "cgpa gpa btech university college",
        "gpa": "cgpa gpa btech",

        "internship": "internship industrial training work experience",

        "project": "project academic project implementation",

        "skills": "technical skills programming languages",

        "achievement": "achievement achievements awards",

        "certificate": "certification certifications certificates"
    }

    expanded_query = query

    for key, value in expansions.items():

        if key in query:

            expanded_query += " " + value

    return expanded_query