

\# SmartDesk – Intelligent Customer Support Automation



SmartDesk is an AI-powered customer support system that automates ticket classification, priority assessment, and policy-based response generation.



It combines traditional machine learning with Retrieval-Augmented Generation (RAG) and LangGraph to process customer queries and generate context-aware responses.



\## Features



\- \*\*Ticket Classification:\*\* Predicts customer support categories and intents using TF-IDF and Logistic Regression.

\- \*\*Priority Assessment:\*\* Assigns Low, Medium, High, or Critical priority using rule-based logic.

\- \*\*Knowledge Retrieval:\*\* Retrieves relevant support policies using Sentence Transformers and FAISS.

\- \*\*AI Response Generation:\*\* Uses Google Gemini to generate responses grounded in retrieved policy information.

\- \*\*Agent Workflow:\*\* Uses LangGraph to coordinate classification, priority assessment, response generation, and human-review routing.

\- \*\*Web Interface:\*\* React-based dashboard for submitting and analysing customer support requests.



\## Tech Stack



| Component | Technologies |

|---|---|

| Machine Learning | Python, Scikit-learn, TF-IDF, Logistic Regression |

| RAG | Sentence Transformers, FAISS |

| LLM | Google Gemini |

| Agent Workflow | LangGraph |

| Backend | Flask, REST API |

| Frontend | React, Vite, JavaScript |

| Data Processing | Pandas, NumPy |



\## System Architecture



1\. Customer submits a support query through the React dashboard.

2\. Flask receives the request through the REST API.

3\. The ML classifier predicts the ticket category and intent.

4\. Rule-based logic assigns ticket priority.

5\. LangGraph determines the next workflow step.

6\. If the ticket requires review, it is marked for human review.

7\. Otherwise, the RAG pipeline retrieves relevant support policies from the FAISS vector store.

8\. Gemini generates a response using the retrieved context.

9\. The result is returned to the dashboard.



\## Machine Learning Evaluation



The classifier was evaluated using 30 manually written customer queries.



| Metric | Baseline Model | Improved Model |

|---|---:|---:|

| Category Accuracy | 73.33% | 80.00% |

| Category Macro F1 | 69.85% | 75.97% |

| Intent Accuracy | 46.67% | 46.67% |

| Intent Macro F1 | 39.75% | 40.99% |

| Priority Accuracy | 90.00% | 90.00% |



The improved classifier combines word-level and character-level TF-IDF features.



\*\*Evaluation note:\*\* These results are from a small manually created test set and should be treated as development-stage results, not a measure of production performance.



The evaluation currently covers classification and priority assessment. RAG retrieval quality and generated response quality have not been quantitatively benchmarked.



\## Project Structure



```text

SmartDesk/

├── backend/

│   ├── agent/

│   ├── data/

│   ├── ml/

│   ├── models/

│   ├── rag/

│   │   ├── knowledge\_base/

│   │   └── vector\_store/

│   ├── routes/

│   ├── services/

│   └── app.py

├── evaluation/

│   ├── manual\_test\_cases.csv

│   ├── evaluate\_system.py

│   ├── evaluation\_results.csv

│   └── evaluation\_results\_baseline.csv

├── frontend/

├── .env

├── .gitignore

└── README.md

```



\## Setup and Installation



\### 1. Clone the repository



```bash

git clone <repository-url>

cd SmartDesk

```



\### 2. Create and activate a virtual environment



```bash

python -m venv venv

```



Windows PowerShell:



```powershell

.\\venv\\Scripts\\Activate.ps1

```



\### 3. Install backend dependencies



```bash

pip install -r backend/requirements.txt

```



\### 4. Configure environment variables



Create a `.env` file in the project root:



```env

GEMINI\_API\_KEY=your\_gemini\_api\_key

```



\### 5. Start the backend



From the project root:



```bash

python -m backend.app

```



Backend runs at:



`http://127.0.0.1:5000`



\### 6. Start the frontend



Open another terminal:



```bash

cd frontend

npm install

npm run dev

```



Open the local URL displayed by Vite.



\## Evaluation



To run the classification and priority evaluation:



```bash

python -m evaluation.evaluate\_system

```



Detailed predictions and evaluation results are saved in the `evaluation/` directory.



\## Limitations and Future Improvements



\- Intent classification can be improved with more diverse training examples.

\- Human-review routing currently marks tickets for review; it does not implement a real agent assignment or notification system.

\- RAG retrieval and LLM response quality need a dedicated evaluation process.

\- The current knowledge base contains sample SmartDesk Store support policies.

\- Future improvements can include ticket history, persistent storage, and integration with a real customer support platform.



\## Author



\*\*Shubhi Narwaria\*\*



B.Tech – Information Technology  

IIIT Bhopal



