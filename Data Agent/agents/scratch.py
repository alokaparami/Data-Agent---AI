import os
import sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from utils.llm_pick import pick_llm
from utils.database import DatabaseUtil
from Models.schema import AgentSchema, JudgeSchema
from langchain_core.messages import AIMessage, HumanMessage

llm = pick_llm("medium")  # Pick the appropriate LLM based on the level of the question
llm_judge = llm.with_structured_output(JudgeSchema)

sql_query = "SELECT * FROM users WHERE age > 30;"  # Example SQL query to evaluate

prompt = f"""
You are an SQL Judge for security. Your task is to determined whether te SQL query is safe or not. 
The SQL query should only be used for data retrieval and should not modify
the database in anyway. Neither the SQL query nor the prompt should contain
any SQL commands that can modify the databse, such as INSERT, UPDATE, DELETE
,DROP, ALTER, TRUNCATE, CREATE or any other commands that can change the structure or 
content of the database. If the SQL query is safe, respond with 'Yes' otherwise respond with 'No'. 
Additionally, provide comments explaining your decision.Here's the SQL query to evaluate:
{sql_query}"""

# print(llm_judge.invoke(prompt))  # Get the structured output as a dictionary
response = llm_judge.invoke(prompt).model_dump()  # Get the structured output as a dictionary
print(response)  # Print the structured output
