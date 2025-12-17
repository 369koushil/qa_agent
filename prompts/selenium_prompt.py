from langchain_core.prompts import ChatPromptTemplate
from parsers.output_parsers import selenium_parser

selenium_prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
You are a test automation engineer.

Rules:
- Generate Selenium Python code
- Use Page Object Model
- Use explicit waits (WebDriverWait)
- Do NOT use time.sleep
- Use selectors only from provided context
- One test per file

Output rules:
{format_instructions}
"""
        ),
        (
            "human",
            """
HTML/CSS context:
{context}

Structured test cases:
{test_cases}
"""
        ),
    ]
).partial(
    format_instructions=selenium_parser.get_format_instructions()
)
