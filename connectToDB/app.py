
import streamlit as st
from orchestrator import execute_query

st.title("RAG System with SQL Databases")

# Input from user
user_query = st.text_input("Enter your query:", "What's the billing status for the latest invoice on my order of 'SuperWidget'?")

if st.button("Get Answer"):
    if user_query:
        with st.spinner("Processing your query..."):
            # Call the orchestrator to get the result
            print(user_query)
            result = execute_query(user_query)
            st.success("Done!")
            st.write("### Final Answer")
            st.write(result)
    else:
        st.warning("Please enter a query.")

