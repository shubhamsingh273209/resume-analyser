import streamlit as st
from groq import Groq
from pypdf import PdfReader

# --- PAGE SETUP ---
st.set_page_config(page_title="AI Resume Analyzer", page_icon="📄")
st.title("📄 AI Resume Analyzer")
st.caption("Powered by Llama 3 on Groq")

# --- API SETUP ---
# We check for the secret key
try:
    client = Groq(api_key=st.secrets["GROQ_API_KEY"])
except Exception as e:
    st.error("⚠️ API Key not found. Please set it in Streamlit Secrets.")
    st.stop()

# --- FUNCTION TO READ PDF ---
def extract_text_from_pdf(uploaded_file):
    try:
        pdf_reader = PdfReader(uploaded_file)
        text = ""
        for page in pdf_reader.pages:
            text += page.extract_text()
        return text
    except Exception as e:
        return f"Error reading PDF: {e}"

# --- MAIN APP ---
uploaded_file = st.file_uploader("Upload Resume (PDF)", type="pdf")

if uploaded_file is not None:
    # 1. Extract Text
    with st.spinner("Reading document..."):
        resume_text = extract_text_from_pdf(uploaded_file)
    
    # 2. Analyze Button
    if st.button("Analyze Resume"):
        # We use Llama 3.1 70B because it is smarter for reading documents
        model_choice = "llama-3.3-70b-versatile"
        
        prompt = f"""
        You are an expert Technical Recruiter at a FAANG company.
        Analyze this resume text:
        ----------------
        {resume_text}
        ----------------
        
        Please provide:
        1. A Score out of 100.
        2. Top 3 Strengths.
        3. Top 3 Fatal Flaws.
        4. Rewrite one specific bullet point to be more result-oriented.
        """

        with st.spinner("Consulting the Hiring Manager..."):
            try:
                completion = client.chat.completions.create(
                    model=model_choice,
                    messages=[{"role": "user", "content": prompt}],
                )
                response = completion.choices[0].message.content
                st.markdown(response)
            except Exception as e:
                st.error(f"Error: {e}")
