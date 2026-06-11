from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
# Import the PDF extraction function you wrote in Phase 1
from extract import extract_text_from_pdf

def calculate_match_score(resume_text, job_description):
    text_corpus = [resume_text, job_description]
    vectorizer = TfidfVectorizer(stop_words='english')
    tfidf_matrix = vectorizer.fit_transform(text_corpus)
    similarity_matrix = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])
    match_percentage = round(similarity_matrix[0][0] * 100, 2)
    return match_percentage

if __name__ == "__main__":
    # 1. Path to your actual PDF file sitting in your folder
    pdf_path = "sample_resume.pdf"
    
    # 2. Extract the text using your Phase 1 engine
    print("[SYSTEM] Extracting text from your PDF...")
    actual_resume_text = extract_text_from_pdf(pdf_path)
    
    # 3. Paste a realistic tech Job Description here to test against
    target_job_description = """
    We are looking for an AI/ML Engineer Intern. The ideal candidate must have a solid foundation 
    in Python programming, understand Database Management Systems (DBMS), and possess foundational 
    knowledge of Machine Learning techniques and data preprocessing. Experience with Git version 
    control and basic data science libraries like scikit-learn or numpy is a big plus.
    """
    
    # 4. Run the calculation
    print("[SYSTEM] Running text analysis and computing similarity...")
    final_score = calculate_match_score(actual_resume_text, target_job_description)
    
    print("\n==========================================")
    print(f"      VANGUARD-01 REAL MATCH METRICS      ")
    print("==========================================")
    print(f"Target Job: AI/ML Engineer Intern")
    print(f"Resulting Score: {final_score}%")
    print("==========================================")