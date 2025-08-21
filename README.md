# Document QA Assistant

An AI-powered question-answering system that allows users to upload documents and get answers to their questions based on the content of those documents.

## Features

- Support for multiple document formats (PDF, DOCX, TXT)
- Natural language question answering
- Simple and intuitive web interface
- Document processing and text extraction
- Vector-based semantic search

## Prerequisites

- Python 3.8+
- Groq API key (get it from [Groq Cloud](https://console.groq.com/))

## Installation

1. Clone this repository:
   ```bash
   git clone <repository-url>
   cd document-qa-assistant
   ```

2. Install the required packages:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

1. Run the application:
   ```bash
   streamlit run app.py
   ```

2. Open your web browser and navigate to `http://localhost:8501`

3. In the sidebar:
   - Enter your OpenAI API key
   - Upload one or more documents (PDF, DOCX, or TXT)
   - Click "Process Documents"

4. Once documents are processed, enter your question in the main interface and click "Get Answer"

## How It Works

1. **Document Processing**: The application extracts text from uploaded documents and splits it into manageable chunks.
2. **Vector Embeddings**: Text chunks are converted into vector embeddings using OpenAI's embeddings.
3. **Semantic Search**: When a question is asked, the system finds the most relevant document chunks.
4. **Answer Generation**: The relevant context is used along with the question to generate an accurate answer using Groq's Mixtral 8x7B model.

## Project Structure

- `app.py`: Main Streamlit application
- `document_processor.py`: Handles document loading and text extraction
- `qa_agent.py`: Implements the question-answering functionality
- `requirements.txt`: Lists all Python dependencies

## License

This project is open-source and available under the MIT License.

## Note

You'll need a valid Groq API key to use this application. The key is only used for processing and is not stored anywhere. Get your API key from [Groq Cloud](https://console.groq.com/).
