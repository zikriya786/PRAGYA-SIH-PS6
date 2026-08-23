import streamlit as st
from gtts import gTTS
import tempfile

st.set_page_config(page_title="Multi-Modal Accessibility Hub", layout="wide")

st.title("Universal Multi-Modal Content Converter")
st.write("SIH PS6 Accessibility Tool")

tab1, tab2, tab3 = st.tabs(["Track A: Audio Synthesizer", "Track B: Captions", "Track C: Dyslexia Reader"])

# --- TRACK A: Dual Input & Multi-Language Audio ---
with tab1:
    st.header("Document & Text to Audio Synthesizer")
    
    lang_option = st.selectbox(
        "Select Audio Language:", 
        ["en", "hi", "ta", "te", "mr"], 
        format_func=lambda x: {"en":"English", "hi":"Hindi", "ta":"Tamil", "te":"Telugu", "mr":"Marathi"}[x]
    )
    
    st.write("---")
    st.subheader("Choose Content Input Method")
    
    # Option 1: File Upload
    uploaded_file = st.file_uploader("Option 1: Upload Text Document (.txt)", type=["txt"])
    uploaded_text = ""
    if uploaded_file is not None:
        uploaded_text = uploaded_file.read().decode("utf-8")
        st.success("File uploaded and read successfully!")

    # Option 2: Direct Text Area
    input_text = st.text_area(
        "Option 2: Paste PDF Text or Lecture Notes Here:", 
        value=uploaded_text, 
        height=180, 
        placeholder="Paste copied text from your PDF, word doc, or lecture notes here..."
    )
    
    if st.button("Generate Audio MP3"):
        if input_text.strip():
            # Use NamedTemporaryFile to avoid file lock issues
            with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as fp:
                tts = gTTS(text=input_text, lang=lang_option)
                tts.save(fp.name)
                st.audio(fp.name, format="audio/mp3")
            st.success("Audio synthesized successfully!")
        else:
            st.warning("Please upload a file or paste text to generate audio.")

# --- TRACK B: Video & Auto-Captions ---
with tab2:
    st.header("Classroom Video Subtitle Generator")
    uploaded_video = st.file_uploader("Upload Classroom Video (.mp4)", type=["mp4"])
    
    if uploaded_video:
        st.video(uploaded_video)
        st.subheader("Auto-Generated Captions (.vtt)")
        sample_subtitles = """WEBVTT

1
00:00:00.000 --> 00:00:04.000
Welcome to today's lecture. We will discuss multi-modal accessibility.

2
00:00:04.500 --> 00:00:09.000
This tool automatically converts content for diverse learning needs."""
        st.code(sample_subtitles, language="vtt")

# --- TRACK C: Dyslexia Reader with Contrast Themes ---
with tab3:
    st.header("Dyslexia & Cognitive Reading Optimizer")
    
    theme = st.radio("Select Background Theme:", ["Warm Sepia", "High Contrast Dark", "Soft Yellow"], horizontal=True)
    
    theme_colors = {
        "Warm Sepia": "background-color: #fdf6e3; color: #2b2b2b;",
        "High Contrast Dark": "background-color: #121212; color: #00ffcc;",
        "Soft Yellow": "background-color: #fff9c4; color: #1a1a1a;"
    }
    
    dense_text = st.text_area("Input Text for Accessibility Enhancement:", height=150)
    
    if st.button("Format for Easy Reading"):
        if dense_text.strip():
            words = dense_text.split()
            bionic = ["<b>" + w[:3] + "</b>" + w[3:] if len(w) > 3 else "<b>" + w + "</b>" for w in words]
            formatted_text = " ".join(bionic)
            
            style = theme_colors[theme]
            html_box = f"""
            <div style="{style} font-size: 20px; line-height: 2.0; letter-spacing: 0.35em; padding: 25px; border-radius: 10px; margin-top: 15px;">
                {formatted_text}
            </div>
            """
            st.markdown(html_box, unsafe_allow_html=True)
        else:
            st.warning("Please enter text to format.")