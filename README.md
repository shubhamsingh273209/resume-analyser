 # 📄 AI Resume Analyzer

![Python](https://img.shields.io/badge/Python-3.9-blue?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=Streamlit&logoColor=white)
![Llama 3](https://img.shields.io/badge/AI-Llama_3-meta?style=for-the-badge&logo=meta&logoColor=white)

### 🚀 Try the App Live
**[Click here to use the AI Resume Analyzer](https://YOUR-STREAMLIT-APP-LINK-HERE)**

---

## 🖼️ Preview
> **Note:** Take a screenshot of your app running, upload it to this repo, and replace the filename below!

![App Screenshot](screenshot.png)

---

## 🛠️ How It Works
This application uses **Llama 3 (via Groq)** to act as an expert Technical Recruiter.
1. **Upload PDF:** The app extracts text using `pypdf`.
2. **AI Analysis:** The text is sent to the 70B parameter model.
3. **Feedback:** You get a score (0-100) and brutal feedback on how to improve.

## 📦 Tech Stack
* **Frontend:** Streamlit
* **AI Engine:** Groq API (Llama 3.3 70B)
* **PDF Parsing:** PyPDF

---

### 💻 How to Run Locally
1. Clone the repository
2. Install dependencies: `pip install -r requirements.txt`
3. Run the app: `streamlit run app.py`
