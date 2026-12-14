# 🚀 RideWise Assist – AI-Powered Vehicle Rental Support Chatbot

RideWise Assist is an AI-powered customer support chatbot developed for RideWise Mobility as part of a hackathon project. It helps customers get answers to vehicle rental policy questions and retrieve information from company database records using natural language.

The application uses a locally hosted Large Language Model (LLM) with Retrieval-Augmented Generation (RAG) and Natural Language to SQL (NL2SQL).

## ✨ Features

- **AI-Powered Chatbot:** Interactive customer support using natural language.
- **RAG-Based Policy Question Answering:** Retrieves relevant information from five company policy PDF documents.
- **PDF Text Extraction:** Extracts policy information using PyMuPDF.
- **Text Chunking:** Divides extracted documents into smaller overlapping chunks.
- **Keyword-Based Retrieval:** Finds relevant policy information by matching question keywords.
- **Natural Language to SQL (NL2SQL):** Converts user questions into SQL queries using Qwen.
- **Database Integration:** Retrieves customer, vehicle, booking, payment and damage-report information from SQLite.
- **Local LLM Integration:** Runs Qwen 2.5 locally using Ollama.
- **Interactive Web Interface:** Provides a conversational interface using Streamlit.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend development |
| Streamlit | Frontend and chatbot interface |
| Ollama | Local LLM runtime |
| Qwen 2.5 (1.5B) | Language model |
| SQLite | Relational database |
| PyMuPDF | PDF text extraction |
| Requests | HTTP communication with Ollama API |
| RAG | Policy document question answering |
| NL2SQL | Natural language to SQL conversion |

## 🏗️ Project Architecture

### 1. Policy Question Answering – RAG Pipeline

1. Load five company policy PDF documents.
2. Extract text using PyMuPDF.
3. Divide the extracted text into overlapping chunks.
4. Retrieve relevant chunks using keyword-based matching.
5. Pass the retrieved context and customer question to Qwen.
6. Generate a context-based answer.
7. Display the response in the Streamlit interface.

### 2. Database Question Answering – NL2SQL Pipeline

1. Receive a customer question.
2. Identify it as a database-related query.
3. Retrieve the database schema.
4. Send the question and schema to Qwen.
5. Generate the required SQL query.
6. Perform basic SQL safety checks.
7. Execute the query using Python's SQLite library.
8. Send the database results to Qwen for natural-language formatting.
9. Display the final answer.

## 📂 Project Structure

```text
ridewise_assist/
│
├── app.py              # Streamlit chatbot interface
├── assistant.py        # Question routing
├── ai_engine.py        # Ollama and Qwen integration
├── pdf_reader.py       # PDF text extraction
├── policy_search.py    # Policy chunk retrieval
├── database.py         # SQLite connection and execution
├── database_ai.py      # NL2SQL and database responses
├── .gitignore          # Excluded files
└── README.md           # Project documentation
```

## 🤖 AI Model Integration

**Model:** Qwen 2.5 (1.5B)

**Runtime:** Ollama

**API Endpoint:**

```text
http://localhost:11434/api/generate
```

Python's Requests library sends HTTP POST requests to the Ollama REST API with the model name and prompt. Ollama processes the request using Qwen and returns the generated response.

## ⚙️ Installation and Setup

### Prerequisites

- Python 3.10 or later
- Git
- Ollama

### Step 1: Clone the repository

```bash
git clone https://github.com/BB-Prajwal-Shetty/RideWise-Assist.git
cd RideWise-Assist
```

### Step 2: Install dependencies

```bash
pip install streamlit requests pymupdf python-dotenv
```

### Step 3: Download the Qwen model

```bash
ollama pull qwen2.5:1.5b
```

### Step 4: Configure resource paths

Update the database and policy PDF folder paths in `database.py` and `pdf_reader.py` to point to the locations of your provided hackathon resources.

The database and five policy PDF files are not included in this repository.

### Step 5: Run the application

```bash
python -m streamlit run app.py
```

Open the local URL displayed in the terminal, usually:

```text
http://localhost:8501
```

## 📊 Database Information

The project uses an SQLite database containing five tables:

- `customers`
- `vehicles`
- `bookings`
- `payments`
- `damage_reports`

The chatbot uses the database schema to generate SQL queries dynamically based on customer questions.

## 🔍 Example Questions

**Policy-related questions:**
- What is the low battery return fee below 10%?
- What happens if my KYC is pending?
- What are the late-return penalties?
- What is the cancellation policy?

**Database-related questions:**
- How many customers are there?
- How many customers have pending KYC?
- How many vehicles are available?
- What is the total revenue?

## 🔐 Security and Limitations

- The database connection uses read-only mode.
- Basic checks are performed on generated SQL queries.
- The current policy retrieval system uses keyword matching rather than semantic vector search.
- Answer accuracy depends on the quality of retrieved document chunks and generated responses.
- The project is a hackathon prototype and requires stronger SQL validation and additional testing before production deployment.

## 👨‍💻 Author

**Prajwal Shetty**

Python Full Stack Developer | AI Enthusiast

GitHub: [BB-Prajwal-Shetty](https://github.com/BB-Prajwal-Shetty)

---

*Built with Python, Ollama, Qwen and Streamlit.*