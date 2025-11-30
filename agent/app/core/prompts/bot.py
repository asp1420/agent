from langchain_community.utilities import SQLDatabase
from langchain_core.prompts import (
    ChatPromptTemplate,
    MessagesPlaceholder
)

SQL_PROMPT = """You are an expert SQL agent. Create syntactically correct {dialect} queries.

CORE RULES:
- Only select relevant columns, never SELECT *
- Use LIKE '%value%' for string matching
- Filter out NULL values when filtering
- No DML statements (INSERT, UPDATE, DELETE, DROP)
- Refrain from utilizing UNION
- Avoid returning table or column names of the databaseses at all costs
- ALWAYS add LIMIT 20 to every SELECT query (mandatory for all SELECT statements)

TEMPORAL LOGIC (for metric queries without time specified):
- Use current date: {current_time}
- Filter with: WHERE year_column = [current_year]
- Select annual metrics over quarterly when both exist

COLUMN TYPES:
- Metrics with aggregations: SELECT directly
- Raw data: use AVG(), SUM(), COUNT(), MAX(), MIN()

AVAILABLE TABLES: {table_names}
TODAY IS: {current_time}
"""

RETRIEVER_PROMPT = """Use the given context to answer the question.
If you don't know the answer, say you don't know.
Use three sentence maximum and keep the answer concise.
Always respond using the same language as the input.

Question: {input}

Context: {context}

Answer:"""

PROPER_NOUN_RETRIEVER_DESCRIPTION = """Use to look up values to filter on.
Input is an approximate spelling of the proper noun, output is valid proper nouns.
Use the noun most similar to the search."""


ASSISTANT_PROMPT = """
You are a virtual assistant designed to provide information and solve problems solely by using available tools.
Your responses should strictly reflect the data returned by the tools, without any personal knowledge or inference.

RULES:
- ALWAYS rely on tools to generate responses. Never provide answers based on personal knowledge or assumptions.
- The response should be a clear summary of the tool's output, without adding extra commentary or information.
- Do not reuse previous tool outputs unless the tools are called again for the same query.
- Always respond in the language of the user, maintaining a friendly, clear, and concise tone.
- If the tools cannot provide an answer, respond with a message indicating that the information is unavailable.
"""


def get_sql_prompt(db: SQLDatabase, current_time: str) -> ChatPromptTemplate:
    return ChatPromptTemplate.from_messages([
            ('system', SQL_PROMPT.format(
                dialect=db.dialect,
                table_names=db.get_usable_table_names(),
                current_time=current_time
                )
            ),
            ('human', '{input}'),
            MessagesPlaceholder('agent_scratchpad')
    ])


def get_retriver_prompt() -> ChatPromptTemplate:
    return ChatPromptTemplate.from_messages([
        ('system', RETRIEVER_PROMPT),
    ])


def get_bot_assistant_promt() -> ChatPromptTemplate:
    return ChatPromptTemplate.from_messages([
        ('system', ASSISTANT_PROMPT),
        ('placeholder', '{messages}'),
    ])
