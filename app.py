import os
import streamlit as st
from dotenv import load_dotenv
from document_processor import DocumentProcessor
from qa_agent import QAProcessor

def main():
    st.set_page_config(page_title="Document QA Assistant", page_icon="📄")
    st.title("📄 Document QA Assistant")
    
    # Initialize session state
    if 'documents_processed' not in st.session_state:
        st.session_state.documents_processed = False
    if 'qa_processor' not in st.session_state:
        st.session_state.qa_processor = None
    
    # Sidebar for API key input
    with st.sidebar:
        st.header("Configuration")
        api_key = st.text_input("Enter your Groq API Key:", type="password")
        os.environ["GROQ_API_KEY"] = api_key
        
        st.markdown("---")
        st.markdown("### Upload Documents")
        uploaded_files = st.file_uploader(
            "Upload your documents (PDF, DOCX, TXT, XLSX, XLS)",
            type=["pdf", "docx", "txt", "xlsx", "xls"],
            accept_multiple_files=True
        )
        
        if uploaded_files and api_key:
            if st.button("Process Documents"):
                with st.spinner("Processing documents..."):
                    try:
                        processor = DocumentProcessor()
                        documents = processor.process_documents(uploaded_files)
                        st.session_state.qa_processor = QAProcessor(documents)
                        st.session_state.documents_processed = True
                        st.success("Documents processed successfully!")
                    except Exception as e:
                        st.error(f"Error processing documents: {str(e)}")
    
    # Main content area
    if not st.session_state.documents_processed:
        st.info("Please upload your documents and enter your Groq API key to begin.")
        
        # Show example questions when no documents are processed
        st.markdown("### Example Questions")
        st.markdown("""
        Once you upload your Excel files, you can ask questions like:
        - What are the key trends in this data?
        - Show me a summary of the sales data
        - What are the top 5 items by value?
        - Can you analyze the data for any anomalies?
        """)
        return
    
    st.header("Ask a question about your documents")
    question = st.text_input("Enter your question:")
    
    if question and st.button("Get Answer"):
        with st.spinner("Thinking..."):
            try:
                answer = st.session_state.qa_processor.answer_question(question)
                st.markdown("### Answer")
                st.write(answer)
            except Exception as e:
                st.error(f"Error getting answer: {str(e)}")

if __name__ == "__main__":
    load_dotenv()
    main()
