
from typing import Optional
from pydantic import BaseModel


class ExtractedParameter(BaseModel):
    parameter: str
    value: Optional[float] = None
    unit: Optional[str] = None
    reference_range: Optional[str] = None
    status: Optional[str] = None


class ExtractedTest(BaseModel):
    test_name: str
    parameters: list[ExtractedParameter]


class ExtractedReport(BaseModel):
    filename: str
    report_date: Optional[str] = None
    tests: list[ExtractedTest]
