from app.schemas.output_schema import (
    EvaluationOutput,
    QuestionEvaluationResult,
    CriterionResult,
    IncorrectClaim
)


def test_valid_evaluation_output():

    result = EvaluationOutput(
        exam_id="101",
        student_id="501",
        evaluation_status="completed",

        results=[
            QuestionEvaluationResult(
                question_id="Q1",
                maximum_marks=5,
                suggested_marks=4,

                criteria_results=[
                    CriterionResult(
                        criterion_id="C1",
                        criterion_name="Definition",
                        maximum_marks=2,
                        marks_awarded=2,
                        reason="Correct definition.",
                        evidence=[
                            "DBMS is software used to manage databases."
                        ]
                    )
                ],

                missing_concepts=["Data independence"],

                incorrect_claims=[
                    IncorrectClaim(
                        student_claim="DBMS increases redundancy.",
                        explanation="This contradicts the reference.",
                        reference_evidence="DBMS reduces data redundancy."
                    )
                ],

                feedback="Good answer, but include data independence.",

                evaluation_status="completed",
                review_priority="normal",
                teacher_review_required=True
            )
        ]
    )

    assert result.results[0].question_id == "Q1"
    assert result.results[0].suggested_marks == 4
    assert result.teacher_approval_required is True

    print("Output schema validation successful!")


if __name__ == "__main__":
    test_valid_evaluation_output()