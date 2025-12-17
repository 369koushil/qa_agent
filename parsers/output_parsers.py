
from models.test_case import TestCase
from models.selenium_case import SeleniumScript
from langchain_core.output_parsers import PydanticOutputParser

test_case_parser = PydanticOutputParser(pydantic_object=TestCase)
selenium_parser = PydanticOutputParser(pydantic_object=SeleniumScript)
