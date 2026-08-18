import streamlit as st
import google.generativeai as genai
import os
from dotenv import load_dotenv

# Load API key
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    st.error("⚠️ API Key not found! Please add your GEMINI_API_KEY to .env file")
    st.stop()

genai.configure(api_key=api_key)

# Set page config
st.set_page_config(
    page_title="Assignment Generator",
    page_icon="📝",
    layout="centered"
)

# Title
st.title("📝 Assignment Idea Generator")
st.markdown("*Stop staring at blank pages - get structured ideas instantly!*")

# Input
topic = st.text_input(
    "Enter your assignment topic:",
    placeholder="e.g., Climate Change Economics, Machine Learning in Healthcare, Shakespeare's Macbeth"
)

# Generate button
if st.button("🚀 Generate Assignment Ideas", type="primary"):
    if not topic:
        st.warning("Please enter a topic first!")
    else:
        with st.spinner("🧠 Generating ideas... This may take a few seconds..."):
            try:
                # Using the working model
                model = genai.GenerativeModel('models/gemini-3.6-flash')
                
                prompt = f"""
                Topic: {topic}
                
                Generate the following for this assignment topic:
                
                1. **5 Unique Thesis Statements** - Different angles, clearly numbered
                2. **Detailed Outline** - With main headings and sub-points
                3. **5 Suggested Research Sources** - Types of sources to look for
                4. **Sample Introduction Paragraph** - Engaging and structured
                
                Format clearly with markdown headings.
                """
                
                response = model.generate_content(prompt)
                
                # Display results
                st.markdown("---")
                st.markdown("### 📚 Your Assignment Ideas")
                st.markdown(response.text)
                
                # Download button
                st.download_button(
                    label="📥 Download as Text",
                    data=response.text,
                    file_name=f"assignment_{topic[:20]}.txt",
                    mime="text/plain"
                )
                
            except Exception as e:
                st.error(f"❌ Error: {e}")

# Footer
st.markdown("---")
st.caption("Built with ❤️ using Gemini API & Streamlit")