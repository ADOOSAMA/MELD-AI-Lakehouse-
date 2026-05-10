# Azure Databricks Lakehouse - MELD Score Analysis System

Medical data analysis system for ICU patient monitoring with natural language query support.

## Features

- MELD score calculation and risk stratification
- Natural language queries on medical data
- Power BI integration with DAX time intelligence
- Bronze → Silver → Gold ETL pipeline on Azure Databricks
- Row-level security and whitelisted DAX queries

## Quick Start

1. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure Databricks**
   - Update `config/databricks_config.yaml` with your credentials
   - Update `config/powerbi_config.yaml` with Power BI settings

3. **Deploy ETL Pipeline**
   ```bash
   python deployment/deploy.py
   ```

4. **Run Applications**
   ```bash
   # Main Streamlit app
   streamlit run meld_score_app.py

   # LLM Q&A interface
   streamlit run powerbi/llm_integration/qa_interface.py
   ```

## Project Structure

```
azure_databricks_lakehouse/
├── meld_score_app.py              # Main Streamlit application
├── notebooks/                      # Databricks ETL notebooks
├── powerbi/llm_integration/       # LLM Q&A interfaces
├── config/                        # Configuration files
├── deployment/                     # Deployment scripts
└── data/                          # Medical data storage
```

## Technical Stack

- Frontend: Streamlit
- Data Processing: PySpark, Pandas
- Analytics: Power BI with DAX
- Cloud: Azure Databricks Lakehouse
- Security: Row-level security, audit logging
