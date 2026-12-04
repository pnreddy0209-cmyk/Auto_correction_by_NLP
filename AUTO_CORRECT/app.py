import streamlit as st
import html

from modules.auto_correction import auto_correct_text


# PAGE CONFIGURATION
st.set_page_config(
    page_title="AUTO CORRECTION | AI Writing Assistant",
    page_icon="✍️",
    layout="wide"
)


# PROFESSIONAL CSS
st.markdown("""
<style>

.stApp {
    background: #0b1020;
    color: #ffffff;
}

header[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    max-width: 1150px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* Header */

.hero {
    background: linear-gradient(135deg, #172554, #312e81, #1e1b4b);
    padding: 35px;
    border-radius: 20px;
    text-align: center;
    border: 1px solid #3730a3;
    margin-bottom: 30px;
}

.hero h1 {
    color: white;
    font-size: 42px;
    font-weight: 800;
    margin-bottom: 10px;
}

.hero p {
    color: #c7d2fe;
    font-size: 16px;
}

/* Section headings */

.section-title {
    font-size: 23px;
    font-weight: 700;
    margin-top: 25px;
    margin-bottom: 15px;
    color: #f8fafc;
}

/* Output cards */

.result-card {
    background: #171f33;
    border: 1px solid #293650;
    border-radius: 15px;
    padding: 22px;
    min-height: 190px;
    margin-bottom: 15px;
}

.result-card h3 {
    color: #93c5fd;
    font-size: 19px;
    margin-bottom: 15px;
}

.result-card .text {
    color: #e2e8f0;
    font-size: 16px;
    line-height: 2;
    white-space: pre-wrap;
    overflow-wrap: anywhere;
}

/* Statistics */

.stat-card {
    background: #171f33;
    border: 1px solid #293650;
    border-radius: 14px;
    padding: 20px;
    text-align: center;
}

.stat-number {
    font-size: 30px;
    font-weight: 800;
    color: #818cf8;
}

.stat-label {
    color: #94a3b8;
    font-size: 14px;
}

/* Buttons */

.stButton > button {
    border-radius: 10px;
    height: 48px;
    font-weight: 700;
    border: 1px solid #6366f1;
}

.stDownloadButton > button {
    border-radius: 10px;
    background: #4f46e5;
    color: white;
    border: none;
    height: 45px;
}

/* Footer */

.footer {
    text-align: center;
    color: #64748b;
    padding: 25px;
    font-size: 13px;
}

</style>
""", unsafe_allow_html=True)


# HEADER
st.markdown("""
<div class="hero">
    <h1>✍️ AUTO CORRECTION</h1>
    <p>AI-Powered Intelligent Spelling Correction System</p>
    <p>Write Better. Communicate Better.</p>
</div>
""", unsafe_allow_html=True)


# INTRODUCTION
st.markdown(
    '<div class="section-title">📝 Text Correction Workspace</div>',
    unsafe_allow_html=True
)

st.write(
    "Enter your English text below. "
    "Our NLP-based system will detect spelling mistakes "
    "and automatically correct them."
)


# USER INPUT
user_text = st.text_area(
    "Enter Your Text",
    height=200,
    placeholder="Start typing your sentence or paragraph here...",
    key="input_text"
)


# BUTTONS
col1, col2 = st.columns(2)

with col1:
    correct_button = st.button(
        "✨  AUTO CORRECT",
        use_container_width=True
    )

with col2:
    clear_button = st.button(
        "🗑️  CLEAR TEXT",
        use_container_width=True
    )


# CLEAR
if clear_button:

    st.session_state["input_text"] = ""
    st.session_state.pop("original_result", None)
    st.session_state.pop("corrected_result", None)
    st.session_state.pop("corrections", None)

    st.rerun()


# CORRECTION
if correct_button:

    if user_text.strip():

        try:

            with st.spinner("AI is correcting your text..."):

                corrected_text, corrections = auto_correct_text(
                    user_text
                )

            st.session_state["original_result"] = user_text
            st.session_state["corrected_result"] = corrected_text
            st.session_state["corrections"] = corrections

        except Exception as error:

            st.error(f"Correction Error: {error}")

    else:

        st.warning("Please enter some text first.")


# RESULTS
if "corrected_result" in st.session_state:

    original = st.session_state["original_result"]
    corrected = st.session_state["corrected_result"]
    corrections = st.session_state["corrections"]

    st.divider()

    st.markdown(
        '<div class="section-title">📊 Correction Results</div>',
        unsafe_allow_html=True
    )

    # STATISTICS
    total_words = len(original.split())
    corrected_words = len(corrections)

    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown(f"""
        <div class="stat-card">
            <div class="stat-number">{total_words}</div>
            <div class="stat-label">Total Words</div>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown(f"""
        <div class="stat-card">
            <div class="stat-number">{corrected_words}</div>
            <div class="stat-label">Corrections Made</div>
        </div>
        """, unsafe_allow_html=True)

    with c3:
        st.markdown("""
        <div class="stat-card">
            <div class="stat-number">100%</div>
            <div class="stat-label">Automatic Processing</div>
        </div>
        """, unsafe_allow_html=True)

    # ORIGINAL AND CORRECTED TEXT
    st.markdown(
        '<div class="section-title">🔍 Text Comparison</div>',
        unsafe_allow_html=True
    )

    left, right = st.columns(2)

    with left:

        safe_original = html.escape(original)

        st.markdown(f"""
        <div class="result-card">
            <h3>📄 Original Text</h3>
            <div class="text">{safe_original}</div>
        </div>
        """, unsafe_allow_html=True)

    with right:

        safe_corrected = html.escape(corrected)

        st.markdown(f"""
        <div class="result-card">
            <h3>✅ Corrected Text</h3>
            <div class="text">{safe_corrected}</div>
        </div>
        """, unsafe_allow_html=True)

    # DETECTED MISTAKES
    st.markdown(
        '<div class="section-title">🔤 Detected Spelling Mistakes</div>',
        unsafe_allow_html=True
    )

    if corrections:

        for wrong, right_word in corrections.items():

            st.markdown(
                f"❌ **{wrong}**  →  "
                f"✅ **{right_word}**"
            )

    else:

        st.success("No spelling changes detected.")

    # FINAL OUTPUT
    st.markdown(
        '<div class="section-title">📥 Download Your Corrected Text</div>',
        unsafe_allow_html=True
    )

    st.download_button(
        label="⬇️ Download Corrected Text",
        data=corrected,
        file_name="AUTO_CORRECTION.txt",
        mime="text/plain",
        use_container_width=True
    )


# FOOTER
st.markdown("""
<div class="footer">
    <hr>
    <h3>AUTO CORRECTION</h3>
    AI-Based Natural Language Processing Project
    <br><br>
    Developed using Python, NLP and Streamlit
    <br>
    © 2026 AUTO CORRECTION
</div>
""", unsafe_allow_html=True)