import os
from langchain_community.document_loaders import (
    PyPDFLoader,
    Docx2txtLoader,
    TextLoader
)

UPLOAD_FOLDER = "data/uploaded"


def save_uploaded_file(uploaded_file):
    """
    Save uploaded file temporarily.
    """

    os.makedirs(UPLOAD_FOLDER, exist_ok=True)

    file_path = os.path.join(
        UPLOAD_FOLDER,
        uploaded_file.name
    )

    with open(file_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    return file_path


def load_documents(uploaded_files):
    """
    Load uploaded documents using
    LangChain document loaders.
    """

    documents = []

    for uploaded_file in uploaded_files:

        file_path = save_uploaded_file(uploaded_file)

        extension = os.path.splitext(file_path)[1].lower()

        if extension == ".pdf":
            loader = PyPDFLoader(file_path)

        elif extension == ".docx":
            loader = Docx2txtLoader(file_path)

        elif extension == ".txt":
            loader = TextLoader(file_path)

        else:
            continue

        documents.extend(loader.load())

    return documents