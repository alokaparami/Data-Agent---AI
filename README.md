# Data-Agent-AI

## Overview

This project showcases modern AI engineering practices including, Multi-agent orchestration with LangGraph,  Intelligent routing based on natural language understanding,  Safety validation for SQL queries, Tool-based agent architecture, Dynamic LLM selection based on task complexity. The main agent acts as an intelligent router that understands user intent and delegates tasks to either the SQL Analyst Agent (for database queries) or the ETL Analyst Agent (for data extraction and transformation operations).

## Features

### Data Agent 

- Receives natural language user queries
- Classifies queries as either SQL or ETL operations
- Routes queries to appropriate sub-agents
- Aggregates results and returns to user

<img width="556" height="502" alt="image" src="https://github.com/user-attachments/assets/35bd13dd-b032-4085-8d81-18a83394e0b6" />

### SQL Analysis Agent

- Natural language to SQL query conversion
- Automatic schema context gathering
- SQL safety validation (prevents harmful operations)
- Query execution on a PostgreSQL database
- Intelligent query refinement

<img width="519" height="875" alt="image" src="https://github.com/user-attachments/assets/52015393-6cb1-46db-84e2-aa60ea1761dc" />
  

### ETL Agent

- API data extraction (JSON to structured formats)
- Data transformation using Pandas
- Multi-format support (CSV, JSON, Parquet)
- Dynamic code generation based on user requirements
- Safe code execution

<img width="483" height="502" alt="image" src="https://github.com/user-attachments/assets/dc2d176f-4927-4a9d-8a26-efe3fb116639" />

### Multi-LLM Support

| Query complexity | Model used |
|------------------|------------|
| Low | Faster, cost-effective LLM |
| Medium | Balanced LLM |
| High | Premium LLM (Open AI) |


## Workflow (SQL Agent)

1. **Query Curation**: refines the user question for clarity
2. **Context Gathering**: fetches database schema details
3. **Prompt Construction**: creates detailed context for the LLM
4. **SQL Generation**: generates the SQL query using the LLM
5. **Safety Check**: validates query safety
6. **Query Execution**: executes the validated query on the database
7. **Answer Generation**: formats and returns the results

## Tech Stack

| Package | Purpose |
|---------|---------|
| `langchain` | Core LLM framework |
| `langgraph` | Multi-agent orchestration |
| `langchain-anthropic` | Claude AI integration |
| `langchain-openai` | OpenAI integration |
| `pandas` | Data processing |
| `psycopg2` | PostgreSQL driver |
| `pydantic` | Data validation |
| `python-dotenv` | Environment configuration |

## This installs:
- langchain: Core LLM framework
- langgraph: Multi-agent orchestration
- langchain-anthropic: Claude AI integration
- langchain-openai: OpenAI integration
- pandas: Data processing
- psycopg2: PostgreSQL driver
- pydantic: Data validation
- python-dotenv: Environment configuration
