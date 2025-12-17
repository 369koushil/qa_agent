from pydantic import BaseModel, Field


class SeleniumScript(BaseModel):
    filename: str = Field(description="Name of the selenium test file")
    content: str = Field(description="Python selenium test code")
