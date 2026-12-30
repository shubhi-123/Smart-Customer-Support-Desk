
# SmartDesk – Intelligent Customer Support Automation

SmartDesk is an AI-powered customer support automation system that classifies customer tickets, assesses their priority, retrieves relevant support policies, and generates context-aware responses.

It combines traditional Machine Learning with Retrieval-Augmented Generation (RAG) and LangGraph to automate the customer support workflow while maintaining human-review routing for tickets that require additional attention.

## Features

- **Ticket Classification:** Predicts customer support categories and intents using TF-IDF and Logistic Regression.
- **Priority Assessment:** Assigns Low, Medium, High, or Critical priority using rule-based logic.
- **Knowledge Retrieval:** Retrieves relevant support policies using Sentence Transformers and FAISS.
- **AI Response Generation:** Uses Google Gemini to generate context-aware responses grounded in retrieved policy information.
- **Agent Workflow:** Uses LangGraph to coordinate classification, priority assessment, response generation, and human-review routing.
- **Web Interface:** React-based dashboard for submitting and analysing customer support requests.

## Tech Stack

| Component | Technologies |
|---|---|
| Machine Learning | Python, Scikit-learn, TF-IDF, Logistic Regression |
| RAG | Sentence Transformers, FAISS |
| LLM | Google Gemini |
| Agent Workflow | LangGraph |
| Backend | Flask, REST API |
| Frontend | React, Vite, JavaScript |
| Data Processing | Pandas, NumPy |

## System Architecture

The SmartDesk workflow follows these steps:

1. **Customer Query:** Customer submits a support request through the React dashboard.
2. **API Request:** Flask receives the request through the REST API.
3. **Ticket Classification:** The ML classifier predicts the ticket category and intent.
4. **Priority Assessment:** Rule-based logic assigns an appropriate priority.
5. **Workflow Orchestration:** LangGraph coordinates the next steps in the workflow.
6. **Human Review:** Tickets requiring additional attention are flagged for human review.
7. **Knowledge Retrieval:** The RAG pipeline retrieves relevant support policies from the FAISS vector store.
8. **Response Generation:** Google Gemini generates a response using the retrieved policy context.
9. **Result Display:** The classification, priority, and generated response are returned to the dashboard.

## Machine Learning Evaluation

The classification system was evaluated using 30 manually written customer queries.

### Model Performance

| Metric | Baseline Model | Improved Model |
|---|---:|---:|
| Category Accuracy | 73.33% | **80.00%** |
| Category Macro F1 | 69.85% | **75.97%** |
| Intent Accuracy | 46.67% | 46.67% |
| Intent Macro F1 | 39.75% | **40.99%** |
| Priority Accuracy | 90.00% | 90.00% |

### Model Improvement

The improved classifier combines word-level and character-level TF-IDF features to capture both semantic patterns and variations in customer query wording.

**Evaluation Note:** These results are based on a small, manually created test set and should be treated as development-stage results rather than production performance estimates.

The current evaluation covers ticket classification and priority assessment. RAG retrieval quality and generated response quality have not yet been quantitatively benchmarked.

## Project Setup

### Prerequisites

- Python
- Node.js and npm
- Google Gemini API Key
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/shubhi-123/Smart-Customer-Support-Desk.git
cd Smart-Customer-Support-Desk
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment.

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install Backend Dependencies

From the project root:

```bash
pip install -r backend/requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root directory.

Add your Gemini API key:

```env
GEMINI_API_KEY=your_gemini_api_key
```

**Note:** Never commit your `.env` file or expose your API key publicly.

### 5. Start the Backend

From the project root:

```bash
python -m backend.app
```

The Flask backend will run at:

```text
http://127.0.0.1:5000
```

### 6. Start the Frontend

Open a separate terminal and navigate to the frontend directory:

```bash
cd frontend
npm install
npm run dev
```

Open the local URL displayed by Vite in your browser.

## Running the Evaluation

To evaluate ticket classification and priority assessment, run the following command from the project root:

```bash
python -m evaluation.evaluate_system
```

Detailed predictions and evaluation results are saved in the `evaluation/` directory.

<img width="1208" height="1215" alt="demo_ss1" src="https://github.com/user-attachments/assets/94fa1e0b-397d-4dfe-a36d-9995deef5f1e" />
<img width="1208" height="1215" alt="demo_ss2" src="https://github.com/user-attachments/assets/4bafd0f9-f406-43a5-8477-8bc186bbbdc7" />


## Limitations and Future Improvements

- Improve intent classification with more diverse and representative training examples.
- Implement actual human-agent assignment and notification functionality.
- Introduce dedicated evaluation metrics for RAG retrieval and LLM-generated responses.
- Expand the knowledge base beyond the current sample SmartDesk Store support policies.
- Add persistent ticket storage and ticket history.
- Integrate with real-world customer support platforms.

## Project Status

SmartDesk currently demonstrates an end-to-end customer support automation workflow combining machine learning, RAG-based knowledge retrieval, LLM response generation, and agent workflow orchestration.

Further improvements are planned to enhance classification reliability, response quality, and real-world usability.


**Built with Python, React, Machine Learning, RAG, Google Gemini, and LangGraph.**


