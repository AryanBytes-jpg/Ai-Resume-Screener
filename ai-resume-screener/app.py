import PyPDF2

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from flask import Flask, render_template, request
import os

# (a) Extract Text from Resume
def extract_text_from_pdf(file_path):
    text = ""
    with open(file_path, "rb") as f:
        reader = PyPDF2.PdfReader(f)
        for page in reader.pages:
            text += page.extract_text()
    return text

def extract_text_from_docx(file_path):
    return docx2txt.process(file_path)

# (b) Matching Algorithm
def get_match_score(resume_text, jd_text):
    documents = [resume_text, jd_text]
    tfidf = TfidfVectorizer().fit_transform(documents)
    score = cosine_similarity(tfidf[0:1], tfidf[1:2])[0][0]
    return round(score * 100, 2)

# Flask App

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/match', methods=['GET', 'POST'])

@app.route('/match', methods=['POST'])
def match():
    job_desc = request.form['job_desc']
    resume = request.files['resume']

    if not job_desc.strip():
        return render_template("index.html", result="Job description is empty", score=None)

    if not resume:
        return render_template("index.html", result="No resume uploaded", score=None)

    # Ensure uploads folder exists
    if not os.path.exists("uploads"):
        os.makedirs("uploads")

    # Save file
    file_path = os.path.join("uploads", resume.filename)
    resume.save(file_path)

    # Extract resume text
    if file_path.endswith(".pdf"):
        resume_text = extract_text_from_pdf(file_path)
    elif file_path.endswith(".docx"):
        resume_text = extract_text_from_docx(file_path)
    else:
        return render_template("index.html", result="Unsupported file format", score=None)

    if not resume_text.strip():
        return render_template("index.html", result="Could not extract text from resume", score=None)

    # Match score
    match_score = get_match_score(resume_text, job_desc)

    return render_template("index.html", result="Resume processed successfully", score=match_score)


if __name__ == '__main__':
    app.run(debug=True)

