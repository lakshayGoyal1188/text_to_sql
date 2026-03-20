Text to SQL using Mistral Ollama and MySQL

Overview
This project converts natural language queries into SQL using a locally hosted Mistral model via Ollama. The generated SQL is executed on a MySQL database and results are returned to the user.

Features
Natural language to SQL conversion
Local LLM using Ollama and Mistral
Dynamic schema extraction using SQLAlchemy
Retry based error correction for failed queries
MySQL database integration
CLI and Streamlit interface
Modular project structure

Architecture
User Input
-> CLI or Streamlit
-> Schema Extraction
-> Prompt Builder
-> LLM Mistral via Ollama
-> SQL Generation
-> SQL Execution
-> Result

If error
-> Retry mechanism
-> LLM fixes query
-> Execute again

Tech Stack
Python
Mistral via Ollama
MySQL
SQLAlchemy
Pandas
Streamlit

Setup

1 Clone repository
git clone https://github.com/lakshayGoyal1188/text_to_sql.git
cd text_to_sql

2 Install dependencies
pip install -r requirements.txt

3 Setup Ollama
ollama pull mistral
ollama run mistral

4 Configure database
Update connection string in db connection file

5 Run CLI
python main.py

6 Run UI
streamlit run app.py

Example Queries
total sales
top 5 customers
sales by region
average order value

Future Improvements
Add query explanation
Support multiple databases
Improve SQL accuracy
Add authentication
