from typing import List, Union, Dict, Any
from PyPDF2 import PdfReader
from docx import Document
import io
import pandas as pd
from langchain.docstore.document import Document as LangchainDocument

class DocumentProcessor:
    def __init__(self):
        self.supported_formats = ['.pdf', '.docx', '.txt']
    
    def process_documents(self, uploaded_files) -> List[LangchainDocument]:
        """Process uploaded files and extract text content."""
        documents = []
        
        for file in uploaded_files:
            file_extension = f".{file.name.split('.')[-1].lower()}"
            
            if file_extension == '.pdf':
                text = self._read_pdf(file)
            elif file_extension == '.docx':
                text = self._read_docx(file)
            elif file_extension == '.txt':
                text = self._read_txt(file)
            elif file_extension in ['.xlsx', '.xls']:
                text = self._read_excel(file)
            else:
                raise ValueError(f"Unsupported file format: {file_extension}")
            
            # Create Langchain document
            doc = LangchainDocument(
                page_content=text,
                metadata={"source": file.name}
            )
            documents.append(doc)
        
        return documents
    
    def _read_pdf(self, file) -> str:
        """Extract text from PDF file."""
        pdf_reader = PdfReader(file)
        text = ""
        for page in pdf_reader.pages:
            text += page.extract_text() or ""
        return text
    
    def _read_docx(self, file) -> str:
        """Extract text from DOCX file."""
        doc = Document(io.BytesIO(file.getvalue()))
        return "\n".join([paragraph.text for paragraph in doc.paragraphs])
    
    def _read_txt(self, file) -> str:
        """Read text from TXT file."""
        return file.getvalue().decode("utf-8")
        
    def _read_excel(self, file) -> str:
        """Read and process Excel file."""
        try:
            # Read all sheets
            excel_data = pd.ExcelFile(file)
            all_sheets_data = []
            
            for sheet_name in excel_data.sheet_names:
                df = pd.read_excel(excel_data, sheet_name=sheet_name)
                
                # Convert dataframe to markdown table
                markdown_table = f"\n## Sheet: {sheet_name}\n"
                markdown_table += df.head().to_markdown(index=False) + "\n"
                
                # Add summary statistics for numerical columns
                num_cols = df.select_dtypes(include=['number']).columns
                if not num_cols.empty:
                    markdown_table += "\n### Summary Statistics\n"
                    markdown_table += df.describe().round(2).to_markdown() + "\n"
                
                all_sheets_data.append(markdown_table)
            
            return "\n\n".join(all_sheets_data)
            
        except Exception as e:
            raise ValueError(f"Error processing Excel file: {str(e)}")
