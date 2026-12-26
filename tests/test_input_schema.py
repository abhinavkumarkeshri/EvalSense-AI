from app.schemas.input_schema import (
    EvaluationInput,
    QuestionInput,
    StudentAnswerInput,
    RubricInput,
    RubricCriterion,
    ReferenceMaterial
)


def test_valid_evaluation_input():

    data = EvaluationInput(
        exam_id="101",
        student_id="501",

        question=QuestionInput(
            question_id="Q1",
            question_text="Explain DBMS and its advantages.",
            maximum_marks=5
        ),

        student_answer=StudentAnswerInput(
            verified_answer_text=(
                "DBMS is software used to manage databases. "
                "It reduces data redundancy."
            ),
            page_numbers=[1],
            ocr_confidence=0.95
        ),

        rubric=RubricInput(
            criteria=[
                RubricCriterion(
                    criterion_id="C1",
                    criterion_name="Definition",
                    maximum_marks=2,
                    expected_concepts=["Database management"]
                ),
                RubricCriterion(
                    criterion_id="C2",
                    criterion_name="Advantages",
                    maximum_marks=3,
                    expected_concepts=["Reduced data redundancy"]
                )
            ]
        ),

        reference_material=[
            ReferenceMaterial(
                reference_id="R1",
                text="DBMS manages databases and reduces redundancy."
            )
        ]
    )

    assert data.question.question_id == "Q1"
    assert data.question.maximum_marks == 5

    print("\nInput schema validation successful!")


if __name__ == "__main__":
    test_valid_evaluation_input()