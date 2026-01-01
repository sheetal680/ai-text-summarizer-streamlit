import streamlit as st
import streamlit.components.v1 as components

# =============================
# Page Configuration
# =============================
st.set_page_config(
    page_title="AI Text Summarizer",
    page_icon="📝",
    layout="centered"
)

# =============================
# App Title
# =============================
st.title("📝 AI Text Summarizer")
st.write("Paste long text and get a clean, concise summary instantly.")

# =============================
# Simple Offline Summarizer
# =============================
def simple_summary(text, length_option):
    sentences = text.split(".")
    sentences = [s.strip() for s in sentences if s.strip()]

    if length_option == "Short (2–3 lines)":
        return ". ".join(sentences[:2]) + "."
    elif length_option == "Medium (5–6 lines)":
        return ". ".join(sentences[:5]) + "."
    else:
        return ". ".join(sentences[:8]) + "."

# =============================
# INPUT SECTION
# =============================
with st.container():
    st.subheader("📥 Input Text")

    input_text = st.text_area(
        "Enter your text here",
        height=250,
        placeholder="Paste article, notes, blog, or research content here..."
    )

    summary_length = st.selectbox(
        "Select summary length",
        ["Short (2–3 lines)", "Medium (5–6 lines)", "Detailed (8–10 lines)"]
    )

    col1, col2 = st.columns(2)

    with col1:
        generate_clicked = st.button("✨ Summarize")

    with col2:
        if st.button("🧹 Clear Input"):
            st.rerun()   # ✅ FIXED HERE

# =============================
# OUTPUT SECTION
# =============================
if generate_clicked:
    if not input_text.strip():
        st.warning("Please enter some text to summarize.")
    else:
        with st.spinner("Generating summary..."):
            summary = simple_summary(input_text, summary_length)

        with st.container():
            st.subheader("✅ Summary")
            st.write(summary)

            # =============================
            # COPY BUTTON (SAFE HTML COMPONENT)
            # =============================
            components.html(
                f"""
                <textarea id="summary_text" style="width:100%; height:140px;">
{summary}
                </textarea>
                <br>
                <button
                    style="
                        margin-top:8px;
                        padding:8px 14px;
                        border-radius:6px;
                        border:none;
                        cursor:pointer;
                        background-color:#4CAF50;
                        color:white;
                        font-size:14px;
                    "
                    onclick="navigator.clipboard.writeText(
                        document.getElementById('summary_text').value
                    )">
                    📋 Copy Summary
                </button>
                """,
                height=230
            )

# =============================
# FOOTER
# =============================
st.markdown("---")
st.markdown(
    "<center>Built with Streamlit • AI Text Summarizer</center>",
    unsafe_allow_html=True
)
