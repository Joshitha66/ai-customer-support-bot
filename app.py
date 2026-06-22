import streamlit as st
import os
from openai import OpenAI

# Initialize client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

st.title("🤖 AI Customer Support Bot")

# User input field
user_query = st.text_input("Ask your question:")

# Add a Submit button
if st.button("Submit"):
    if user_query.strip() != "":
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are a helpful customer support assistant."},
                {"role": "user", "content": user_query}
            ]
        )
        st.write("Bot:", response.choices[0].message.content)
    else:
        st.warning("Please enter a question before submitting.")
