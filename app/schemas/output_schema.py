from typing import Optional, Literal
from pydantic import BaseModel, Field


class CriterionResult(BaseModel):
    criterion_id: str
    criterion_name: str

    maximum_marks: float = Field(ge=0)
    marks_awarded: float = Field(ge=0)

    reason: str
    evidence: list[str] = Field(default_factory=list)


class IncorrectClaim(BaseModel):
    student_claim: str
    explanation: str
    reference_evidence: Optional[str] = None


class QuestionEvaluationResult(BaseModel):
    question_id: str

    maximum_marks: float = Field(gt=0)
    suggested_marks: float = Field(ge=0)

    criteria_results: list[CriterionResult]

    missing_concepts: list[str] = Field(default_factory=list)

    incorrect_claims: list[IncorrectClaim] = Field(
        default_factory=list
    )

    feedback: str

    evaluation_status: Literal[
        "completed",
        "needs_review",
        "failed"
    ]

    review_priority: Literal[
        "normal",
        "medium",
        "high"
    ] = "normal"

    teacher_review_required: bool = True

    uncertainty_flags: list[str] = Field(
        default_factory=list
    )

    review_reasons: list[str] = Field(
        default_factory=list
    )


class EvaluationOutput(BaseModel):
    exam_id: str
    student_id: str

    evaluation_status: Literal[
        "completed",
        "partially_completed",
        "failed"
    ]

    results: list[QuestionEvaluationResult]

    teacher_approval_required: bool = True