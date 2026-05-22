import streamlit as st
from google import genai
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Configure Gemini client
client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

# Streamlit UI
st.title("AI Message Generator")

message_type = st.selectbox(
    "Select Message Type:",
    [
        "Professional Email",
        "LinkedIn Message",
        "Twitter DM",
        "Cold Outreach"
    ]
)

tone = st.selectbox(
    "Select Tone:",
    [
        "Professional",
        "Friendly",
        "Formal",
        "Concise",
        "Persuasive",
        "Empathetic",
        "Casual"
    ]
)

purpose = st.text_input(
    "Enter the Purpose of the Message:"
)

recipient = st.text_input(
    "Enter the Recipient's Name:"
)

user_prompt = st.text_area(
    "Enter Additional Details or Context:"
)

# Generate Button
if st.button("Generate Message"):

    if not purpose:
        st.warning("Please enter the purpose of the message.")
    else:

        prompt = f"""
        Generate a {tone} {message_type} for {recipient}.

        Purpose:
        {purpose}

        Additional Details:
        {user_prompt}

        Make the message clear, engaging, and appropriate
        for the selected tone and message type.
        """

        try:
            response = client.models.generate_content(
                model="gemini-2.0-flash",
                contents=prompt
            )

            st.subheader("Generated Message")
            st.write(response.text)

        except Exception as e:
            st.error(f"Error: {e}")