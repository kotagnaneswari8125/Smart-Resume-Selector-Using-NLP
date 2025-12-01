# import os
# from sklearn.feature_extraction.text import TfidfVectorizer
# from sklearn.metrics.pairwise import cosine_similarity

# def load_job_description():
#     try:
#         with open('job_description.txt', 'r', encoding='utf-8') as f:
#             return f.read()
#     except Exception as e:
#         print(f"Error loading job description: {e}")
#         return ""

# def rank_resumes(job_description):
#     resume_folder = 'resumes'
#     resumes = []
#     try:
#         for filename in os.listdir(resume_folder):
#             if filename.endswith('.txt'):
#                 with open(os.path.join(resume_folder, filename), 'r', encoding='utf-8') as f:
#                     resumes.append((filename, f.read()))
#     except Exception as e:
#         print(f"Error reading resumes: {e}")
#         return []

#     if not resumes:
#         print("No resumes found.")
#         return []

#     documents = [job_description] + [resume[1] for resume in resumes]
#     try:
#         tfidf_vectorizer = TfidfVectorizer().fit_transform(documents)
#         cosine_similarities = cosine_similarity(tfidf_vectorizer[0:1], tfidf_vectorizer).flatten()
#         scores = list(enumerate(cosine_similarities[1:], 1))
#         ranked_resumes = sorted(scores, key=lambda x: x[1], reverse=True)
#         ranked_resumes = [(resumes[i-1][0], resumes[i-1][1], score) for i, score in ranked_resumes]
#         return ranked_resumes
#     except Exception as e:
#         print(f"Error in ranking logic: {e}")
#         return []


# any file format

import os
import fitz  # PyMuPDF
from docx import Document
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def load_job_description():
    try:
        with open('job_description.txt', 'r', encoding='utf-8') as f:
            return f.read()
    except Exception as e:
        print(f"Error loading job description: {e}")
        return ""

def convert_pdf_to_text(pdf_path):
    text = ""
    try:
        doc = fitz.open(pdf_path)
        for page in doc:
            text += page.get_text()
    except Exception as e:
        print(f"Error converting PDF to text: {e}")
    return text

def convert_docx_to_text(docx_path):
    text = ""
    try:
        doc = Document(docx_path)
        for paragraph in doc.paragraphs:
            text += paragraph.text
    except Exception as e:
        print(f"Error converting DOCX to text: {e}")
    return text

def read_resume(file_path):
    _, ext = os.path.splitext(file_path)
    if ext == '.pdf':
        return convert_pdf_to_text(file_path)
    elif ext == '.docx':
        return convert_docx_to_text(file_path)
    elif ext == '.txt':
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                return f.read()
        except Exception as e:
            print(f"Error reading text file: {e}")
            return ""
    else:
        print(f"Unsupported file format: {ext}")
        return ""

def rank_resumes(job_description):
    resume_folder = 'resumes'
    resumes = []
    try:
        for filename in os.listdir(resume_folder):
            file_path = os.path.join(resume_folder, filename)
            if filename.endswith(('.pdf', '.docx', '.txt')):
                resumes.append((filename, read_resume(file_path)))
    except Exception as e:
        print(f"Error reading resumes: {e}")
        return []

    if not resumes:
        print("No resumes found.")
        return []

    documents = [job_description] + [resume[1] for resume in resumes]
    try:
        tfidf_vectorizer = TfidfVectorizer().fit_transform(documents)
        cosine_similarities = cosine_similarity(tfidf_vectorizer[0:1], tfidf_vectorizer).flatten()
        scores = list(enumerate(cosine_similarities[1:], 1))
        ranked_resumes = sorted(scores, key=lambda x: x[1], reverse=True)
        ranked_resumes = [(resumes[i-1][0], resumes[i-1][1], score) for i, score in ranked_resumes]
        return ranked_resumes
    except Exception as e:
        print(f"Error in ranking logic: {e}")
        return []
