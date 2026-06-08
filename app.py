import streamlit as st
import pandas as pd
import plotly.express as px
import re
from docx import Document
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from pipeline.preprocess import clean_text, split_sentences


# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="Plagix AI", layout="wide")


# ---------------- AESTHETIC BACKGROUND ----------------
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #0f172a, #1e293b, #0f172a);
    color: white;
}
h1, h2, h3 {
    color: #38bdf8;
}
.block-container {
    padding-top: 2rem;
}
</style>
""", unsafe_allow_html=True)


st.title("🧠 Plagix AI – Plagiarism Detection Engine")


# ---------------- SIDEBAR ----------------
st.sidebar.header("📂 Upload Documents")

file1 = st.sidebar.file_uploader("Upload Original Document", type=["txt", "docx"])
file2 = st.sidebar.file_uploader("Upload Submitted Document", type=["txt", "docx"])

st.sidebar.markdown("---")
st.sidebar.info("⚡ TF-IDF based similarity engine")


# ---------------- FILE READER ----------------
def read_file(file):
    if file.name.endswith(".txt"):
        text = file.read().decode("utf-8", errors="ignore")
    elif file.name.endswith(".docx"):
        doc = Document(file)
        text = "\n".join([p.text for p in doc.paragraphs])
    else:
        text = ""

    text = re.sub(r"\s+", " ", text)
    return text.strip()


# ---------------- MAIN ----------------
if file1 and file2:

    text1_raw = read_file(file1)
    text2_raw = read_file(file2)

    # ---------------- TWO COLUMN VIEW ----------------
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("📄 Original Document")
        st.text_area("", text1_raw, height=300)

    with col2:
        st.subheader("📄 Submitted Document")
        st.text_area("", text2_raw, height=300)

    # ---------------- PREPROCESS ----------------
    text1 = clean_text(text1_raw)
    text2 = clean_text(text2_raw)

    sentences = split_sentences(text2)
    sentences = [s for s in sentences if len(s.split()) > 3]

    matches = []
    scores = []

    # ---------------- TF-IDF ----------------
    for sent in sentences:
        docs = [text1, clean_text(sent)]

        tfidf = TfidfVectorizer()
        vectors = tfidf.fit_transform(docs)

        sim = cosine_similarity(vectors[0:1], vectors[1:2])[0][0]

        if sim >= 0.25:
            matches.append(sent)
            scores.append(sim)

    total = len(sentences)

    if total == 0:
        final_score = 0
    else:
        final_score = round((len(matches) / total) * 100, 2)

    final_score = min(final_score, 95)


    # ---------------- DASHBOARD CARDS ----------------
    st.markdown("## 📊 Analysis Dashboard")

    c1, c2, c3 = st.columns(3)

    c1.metric("📌 Plagiarism Score", f"{final_score}%")
    c2.metric("📑 Matched Sentences", len(matches))
    c3.metric("📄 Total Sentences", total)

    # ---------------- STATUS ----------------
    if final_score < 25:
        st.success("🟢 Low Risk Document")
    elif final_score < 65:
        st.warning("🟡 Medium Risk Document")
    else:
        st.error("🔴 High Risk Document")


    # ---------------- MATCHED CONTENT ----------------
    st.markdown("## 🔴 Matched Content")

    if matches:
        for m in matches:
            st.markdown(f"🔴 {m}")
    else:
        st.info("No significant matches found")


    # ---------------- GRAPH ----------------
    st.markdown("## 📈 Similarity Distribution")

    df = pd.DataFrame({
        "Type": ["Matched", "Unmatched"],
        "Count": [len(matches), total - len(matches)]
    })

    fig = px.pie(df, names="Type", values="Count", hole=0.4)
    st.plotly_chart(fig, use_container_width=True)

else:
    st.info("⬅ Upload both documents from sidebar to start analysis")