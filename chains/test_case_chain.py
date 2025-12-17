from langchain_openai import ChatOpenAI
from prompts.test_case_prompt import test_case_prompt
from parsers.output_parsers import test_case_parser
from dotenv import load_dotenv
load_dotenv()

llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0
)

test_case_chain = (
    test_case_prompt
    | llm
    | test_case_parser
)


'''
selenium_code = selenium_chain.invoke(
    {
        "context": html_css_context,
        "test_cases": test_case_result.json()
    }
)

# selenium_code is SeleniumScript


result = test_case_chain.invoke(
    {
        "context": retrieved_docs_text,
        "query": user_query
    }
)

# result is TestCaseList

'''
