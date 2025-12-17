from langchain_core.prompts import ChatPromptTemplate
from parsers.output_parsers import test_case_parser

test_case_prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
You are a senior QA engineer.

Your task:
- Generate detailed functional and negative test cases
- Use ONLY the provided context
- Do NOT assume anything outside context
- Cover validations and edge cases

Output rules:
{format_instructions}
"""
        ),
        (
            "human",
            """
Application context:
{context}

User request:
{query}
"""
        ),
    ]
).partial(
    format_instructions=test_case_parser.get_format_instructions()
)
