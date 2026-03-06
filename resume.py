import streamlit as st
import pdfplumber
import base64

st.set_page_config(page_title="Resume Analyser", page_icon="📄", layout="wide")

st.title("📄 Resume Analyser")

uploaded_files = st.file_uploader("Upload PDF Resumes", type=["pdf"], accept_multiple_files=True)

if uploaded_files:
    for file in uploaded_files:
        st.subheader(f"📘 {file.name}")
        cols = st.columns(2)

        # Left side: PDF preview
        with cols[0]:
            pdf_data = file.read()
            base64_pdf = base64.b64encode(pdf_data).decode("utf-8")
            pdf_display = f'<iframe src="data:application/pdf;base64,{base64_pdf}" width="100%" height="500"></iframe>'
            st.markdown(pdf_display, unsafe_allow_html=True)

        # Right side: Extracted text
        with cols[1]:
            try:
                with pdfplumber.open(file) as pdf:
                    text = ""
                    for page in pdf.pages:
                        text += page.extract_text() or ""
                if text.strip():
                    st.text_area("Extracted Text", text, height=500)
                else:
                    st.warning("No readable text found in this PDF.")
            except Exception as e:
                st.error(f"Error reading {file.name}: {e}")
