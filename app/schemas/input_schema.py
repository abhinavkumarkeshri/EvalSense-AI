from pydantic import BaseModel, Field
from typing import Optional


class QuestionInput(BaseModel):
    question_id: str
    question_text: str
    maximum_marks: float = Field(gt=0)


class StudentAnswerInput(BaseModel):
    verified_answer_text: str
    page_numbers: list[int] = Field(default_factory=list)
    ocr_confidence: Optional[float] = Field(
        default=None,
        ge=0,
        le=1
    )


class RubricCriterion(BaseModel):
    criterion_id: str
    criterion_name: str
    description: Optional[str] = None
    maximum_marks: float = Field(ge=0)
    expected_concepts: list[str] = Field(default_factory=list)


class RubricInput(BaseModel):
    criteria: list[RubricCriterion]


class ReferenceMaterial(BaseModel):
    reference_id: str
    text: str
    source_type: str = "teacher_approved"


class EvaluationInput(BaseModel):
    exam_id: str
    student_id: str

    question: QuestionInput
    student_answer: StudentAnswerInput
    rubric: RubricInput

    reference_material: list[ReferenceMaterial] = Field(
        default_factory=list
    )