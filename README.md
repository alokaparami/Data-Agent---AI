# Data-Agent-AI

## Overview

This project showcases modern AI engineering practices including, Multi-agent orchestration with LangGraph,  Intelligent routing based on natural language understanding,  Safety validation for SQL queries, Tool-based agent architecture, Dynamic LLM selection based on task complexity. The main agent acts as an intelligent router that understands user intent and delegates tasks to either the SQL Analyst Agent (for database queries) or the ETL Analyst Agent (for data extraction and transformation operations).

## Features

### SQL Analysis Agent

- Natural language to SQL query conversion
- Automatic schema context gathering
- SQL safety validation (prevents harmful operations)
- Query execution on a PostgreSQL database
- Intelligent query refinement

### ETL Agent

- API data extraction (JSON to structured formats)
- Data transformation using Pandas
- Multi-format support (CSV, JSON, Parquet)
- Dynamic code generation based on user requirements
- Safe code execution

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
