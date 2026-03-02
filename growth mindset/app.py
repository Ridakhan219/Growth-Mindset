import streamlit as st
import random

# 1. Page Configuration
st.set_page_config(page_title="Growth Mindset Pro", page_icon="🚀", layout="wide")

# 2. Custom CSS for Styling 
st.markdown("""
    <style>
    .main {
        background-color: #f0f2f6;
    }
    .stButton>button {
        width: 100%;
        border-radius: 20px;
        background-color: #4CAF50;
        color: white;
        transition: 0.3s;
        border: none;
        padding: 10px;
    }
    .stButton>button:hover {
        background-color: #45a049;
        transform: scale(1.02);
    }
    .quote-box {
        padding: 20px;
        border-left: 5px solid #4CAF50;
        background-color: #ffffff;
        border-radius: 10px;
        font-style: italic;
        box-shadow: 2px 2px 10px rgba(0,0,0,0.1);
    }
    </style>
    """, unsafe_allow_html=True)

# 3. Sidebar - Profile Section
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/3135/3135715.png", width=100)
    st.title("My Growth Space")
    st.info("Level: Growth Beginner 🌱")
    st.write("---")
    st.write("### Today's Goal")
    st.checkbox("Read a technical blog")
    st.checkbox("Fix 1 Bug")
    st.checkbox("Practice Mindfulness")

# 4. Main Header
st.title("🚀 The Ultimate Growth Mindset Hub")
st.write("---")

# 5. Random Quote Generator
quotes = [
    "“Mistakes are proof that you are trying.”",
    "“Your only limit is your mind.”",
    "“I am not failing, I am learning.”",
    "“Hard work beats talent when talent doesn't work hard.”"
]
st.markdown(f'<div class="quote-box">{random.choice(quotes)}</div>', unsafe_allow_html=True)

# 6. Content Columns
st.write("##") # Thori space ke liye
col1, col2 = st.columns(2)

with col1:
    st.header("🧠 Core Principles")
    st.write("""
    - **Embrace Challenges:** See them as opportunities.
    - **Persistence:** Never give up easily.
    - **Criticism:** Learn from every feedback.
    """)

with col2:
    st.header("📊 Your Daily Progress")
    progress = st.slider("How much did you learn today?", 0, 100, 50)
    st.progress(progress)

# 7. Interactive Journal Section
st.write("---")
st.header("📝 Digital Growth Journal")
user_thought = st.text_area("What was your 'Aha!' moment today?", placeholder="Today I learned that...")

if st.button("Add to my Journey"):
    if user_thought:
        st.balloons() 
        st.success("Entry Saved! You are one step closer to your goal.")
        with st.expander("View Your Reflection"):
            st.write(f"**Today's Thought:** {user_thought}")
    else:
        st.error("Please write something to save your progress!")

# 8. Interactive Challenge
st.write("---")
st.subheader("⚡ Quick Challenge")
if st.button("Random challenge!"):
    challenges = ["Explain a complex concept to a friend", "Write 10 lines of code without errors", "Learn 5 new English words"]
    st.info(random.choice(challenges))

# Footer
st.markdown("---")
st.markdown("<center>Made by 💙<b>RIDA KHAN</b> </center>", unsafe_allow_html=True)