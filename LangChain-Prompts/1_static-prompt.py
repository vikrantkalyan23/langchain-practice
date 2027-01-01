import streamlit as st
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")

try:
    st.header("Personal Tool")
    user_input =st.text_input("Write your prompt here")
    
    if st.button("Submit"):
        result = model.invoke(user_input)
        response = result.content
        
        if isinstance(response, list):
            response = next(
            (
                block["text"]
                for block in response
                    if block.get("type") == "text"
            ),
            ""
            )
        st.write(response)
    
except Exception as e:
    print("Error : ",e)
    
    
    
# streamlit run 1_static-prompt.py

# OR

# python -m streamlit run 1_static-prompt.py