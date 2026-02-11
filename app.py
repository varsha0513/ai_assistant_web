import streamlit as st
import os
from dotenv import load_dotenv
from openai import OpenAI

# Load environment variables
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

# Create OpenAI client
client = OpenAI(api_key=api_key)

# Streamlit UI
st.set_page_config(page_title="AI Assistant")
st.title("🤖 AI Assistant - Prompt Engineering Project")

# Task selection
task = st.selectbox(
    "Choose a Task",
    ["Answer a Question", "Summarize Text",
     "Explain a Concept"]
)

# Input box
user_input = st.text_area("Enter your question, text, or concept:")

# On button click
if st.button("Generate Response"):
    if not user_input.strip():
        st.warning("Please enter some input.")
    else:
        with st.spinner("Thinking..."):
            # Define prompt based on task
            if task == "Answer a Question":
                prompt = (
                    "Answer this question briefly "
                    "and accurately:\n\n"
                    f"{user_input}"
                )
            elif task == "Summarize Text":
                prompt = (
                    "Summarize the following text "
                    "in simple terms:\n\n"
                    f"{user_input}"
                )
            elif task == "Explain a Concept":
                prompt = (
                    "Explain this concept in "
                    "easy language:\n\n"
                    f"{user_input}"
                )

            try:
                # Call OpenAI ChatCompletion API
                response = client.chat.completions.create(
                    model="gpt-3.5-turbo",
                    messages=[
                        {
                            "role": "system",
                            "content": "You are a "
                            "helpful AI assistant."
                        },
                        {"role": "user", "content": prompt}
                    ],
                    temperature=0.7,
                    max_tokens=500
                )

                output = response.choices[0].message.content
                st.success("✅ AI Response:")
                st.write(output)

            except Exception as e:
                st.error(f"Something went wrong: {e}")
