from pydantic import BaseModel, Field
from typing import List


class TestCase(BaseModel):
    test_id: str = Field(description="Unique test case id")
    title: str = Field(description="Short title of the test case")
    preconditions: List[str]
    steps: List[str]
    expected_result: str


class TestCaseList(BaseModel):
    test_cases: List[TestCase]
