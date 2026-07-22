from openai import OpenAI

from backend.config import OPENROUTER_API_KEY


# --------------------------------------------------
# OpenRouter Client
# --------------------------------------------------

client = OpenAI(
    api_key=OPENROUTER_API_KEY,
    base_url="https://openrouter.ai/api/v1"
)


# --------------------------------------------------
# Generate Answer
# --------------------------------------------------

def generate_answer(
    context,
    question,
    chat_history
):
    """
    Generate answer using OpenRouter.
    """

    # -----------------------------------------
    # Previous Conversation
    # -----------------------------------------

    history = ""

    for msg in chat_history[-6:]:

        history += f"{msg['role']}: {msg['content']}\n"

    # -----------------------------------------
    # Prompt
    # -----------------------------------------

    prompt = f"""
You are an Enterprise Retrieval-Augmented Generation (RAG) Assistant.

Your job is to answer questions ONLY using the retrieved context.

IMPORTANT RULES

1. Use semantic understanding instead of exact keyword matching.

Examples:

- 10th = Class X = SSC = Secondary School = CBSE School
- 12th = Intermediate = HSC = Junior College
- CGPA = GPA
- Internship = Industrial Training
- Project = Academic Project

2. Continue the conversation naturally using previous chat history whenever needed.

3. The retrieved context may contain information from multiple uploaded documents.

4. If multiple documents are present and the user asks to compare them:
   - Mention each document by its filename.
   - Compare similarities.
   - Compare differences.
   - Present the comparison clearly.

5. Never invent information.

6. If the answer is not present in the retrieved context, reply exactly:

I couldn't find that information in the uploaded documents.

--------------------------------------------------

Previous Conversation

{history}

--------------------------------------------------

Retrieved Context

{context}

--------------------------------------------------

Current Question

{question}

--------------------------------------------------

Answer:
"""

    # -----------------------------------------
    # Debug
    # -----------------------------------------

    print("USING MODEL: mistralai/ministral-14b-2512")

    print("\n========== PROMPT SENT ==========\n")
    print(prompt)
    print("\n=================================\n")

    # -----------------------------------------
    # Call LLM
    # -----------------------------------------

    response = client.chat.completions.create(

        model="mistralai/ministral-14b-2512",

        messages=[

            {
                "role": "system",
                "content": """
You are an Enterprise Retrieval-Augmented Generation (RAG) Assistant.

Always answer ONLY using the retrieved context.

Never hallucinate or invent information.

If multiple uploaded documents are present, identify each document by its filename and compare them clearly whenever the user requests a comparison.

If the answer is not available in the retrieved context, reply exactly:

I couldn't find that information in the uploaded documents.
"""
            },

            {
                "role": "user",
                "content": prompt
            }

        ],

        temperature=0.3,
        max_tokens=700

    )

    return response.choices[0].message.content