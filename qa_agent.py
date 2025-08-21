from typing import List
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_groq import ChatGroq
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain.chains import RetrievalQA
from langchain.docstore.document import Document as LangchainDocument

class QAProcessor:
    def __init__(self, documents: List[LangchainDocument]):
        self.documents = documents
        self.vectorstore = self._create_vector_store()
        self.qa_chain = self._create_qa_chain()
    
    def _create_vector_store(self):
        """Create a vector store from the processed documents."""
        # Split documents into chunks
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200,
            length_function=len
        )
        
        texts = text_splitter.split_documents(self.documents)
        
        # Create vector store with local embeddings
        embeddings = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2"
        )
        return FAISS.from_documents(texts, embeddings)
    
    def _create_qa_chain(self):
        """Create a QA chain for answering questions."""
        llm = ChatGroq(temperature=0.7, model_name="mixtral-8x7b-32768")
        retriever = self.vectorstore.as_retriever(
            search_type="similarity",
            search_kwargs={"k": 4}
        )
        
        return RetrievalQA.from_chain_type(
            llm=llm,
            chain_type="stuff",
            retriever=retriever,
            return_source_documents=True
        )
    
    def answer_question(self, question: str) -> str:
        """Get an answer to a question based on the processed documents."""
        if not question.strip():
            return "Please enter a valid question."
        
        try:
            result = self.qa_chain({"query": question})
            return result["result"]
        except Exception as e:
            return f"Error generating answer: {str(e)}"
