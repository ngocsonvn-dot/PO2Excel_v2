import streamlit as st
from modules.pdf_engine import PDFEngine
from core.file_utils import save_file

def render_dashboard():

    st.title("📊 PO2Excel Professional")

    st.subheader("Sprint 2.1 — Structured PDF Engine")

    file = st.file_uploader("Upload PDF", type=["pdf"])

    if file:

        path = save_file(file, "temp.pdf")

        engine = PDFEngine(path).load()
        data = engine.to_structured()

        st.success("Structured extraction completed 🚀")

        st.write("## PO Info")
        st.json({
            "PO Number": data["po_no"],
            "Total": data["total"],
            "Pages": data["pages"]
        })

        st.write("## Page Data")
        st.json(data["pages_data"])