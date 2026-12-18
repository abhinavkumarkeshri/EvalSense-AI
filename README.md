# EvalSense AI

**AI-assisted evaluation of handwritten descriptive answer sheets**

EvalSense AI is a teacher-in-the-loop system designed to help evaluate
English-language handwritten descriptive answers across multiple
subjects. It converts scanned answer sheets into verified text,
evaluates responses against teacher-approved rubrics and reference
material using retrieval-augmented generation (RAG), and presents
suggested marks and feedback for teacher review.

> **Core principle:** AI provides evidence-based evaluation suggestions;
> teachers review and approve the final marks.

## Project Scope

-   English-language handwritten descriptive answers.
-   Multiple subjects and configurable exams.
-   Question-wise evaluation using maximum marks and teacher-approved
    criteria.
-   Scanned answer sheets supplied as PDFs or images.
-   Teacher verification of OCR output before AI evaluation.
-   Criterion-wise suggested marks, supporting evidence, missing
    concepts, and constructive feedback.
-   Teacher review, result publication, and exam analytics.

Multilingual answer evaluation is not part of the scope represented in
the current workflow.

## End-to-End Workflow

The system is organized into four stages.

### 1. Teacher Setup

1.  The teacher logs in through the web application.
2.  Creates a subject and exam.
3.  Adds questions and configures the maximum marks for each question.
4.  Uses an LLM-assisted rubric generator to create suggested
    criterion-wise marking guidance (for example, content, explanation,
    and clarity).
5.  Edits and approves the rubric, including the final criteria and mark
    allocation.
6.  Uploads reference answers, model answers, key points, or notes.

**Important:** AI-generated rubrics are suggestions. The teacher
approves the rubric used for evaluation.

### 2. Answer Sheet Processing (OCR)

1.  The student answer sheet is uploaded as a scanned PDF or image.
2.  **PyMuPDF** renders PDF pages individually (the workflow specifies
    300 DPI).
3.  **OpenCV** preprocesses page images through operations such as
    denoising, deskewing, and contrast enhancement.
4.  **PaddleOCR** detects text regions and recognizes handwritten
    content, producing text, bounding boxes, and confidence information.
5.  Pages flagged as failed or low quality enter a retry path:
    -   Re-render at a higher DPI.
    -   Reprocess the image with OpenCV.
    -   Run OCR again with PaddleOCR.
6.  If the page is still unsuccessful, it is sent for manual review and
    correction/re-upload by the teacher.
7.  The recognized text goes through spelling and terminology
    verification. The workflow identifies possible checks such as
    LanguageTool/SymSpell, subject glossaries, and LLM-assisted
    correction.
8.  A teacher verifies and approves corrections.
9.  Both the **original OCR text** and the **corrected text** are
    retained separately.
10. Verified text is segmented question-wise using the question
    layout/marks and teacher verification.

The original OCR output should remain available for traceability;
correction should not silently overwrite it.

### 3. AI Evaluation (RAG-Based)

1.  Approved reference material and rubric criteria are divided into
    chunks.
2.  **Sentence Transformers (`all-MiniLM-L6-v2`)** generate embeddings
    for the reference chunks.
3.  Embeddings are stored in **Qdrant**, the vector database.
4.  Verified student answers are also embedded.
5.  The system retrieves relevant reference-answer and rubric chunks
    from Qdrant.
6.  An LLM (Gemini or Groq) receives:
    -   The question.
    -   Maximum marks.
    -   Approved rubric.
    -   Verified student answer.
    -   Retrieved reference/rubric context.
7.  The LLM returns structured evaluation suggestions, including:
    -   Criterion-wise evaluation and suggested marks.
    -   Evidence found in the student's answer.
    -   Missing concepts and possible factual issues.
    -   Constructive feedback for the student.
8.  Backend validation enforces the rubric's mark limits, calculates
    totals, and prepares an evaluation summary for teacher review.

**Role of semantic similarity:** Sentence Transformer similarity is a
supporting retrieval/evidence signal. It is **not** the marks formula
and should not independently determine a student's score.

### 4. Review and Results

1.  A review-priority mechanism combines LLM analysis with deterministic
    rules.
2.  It considers OCR confidence, missing rubric evidence,
    contradictions, and uncertainty.
3.  Cases are classified for routine review or priority review.
4.  The teacher reviews the scanned page, OCR text, rubric, evidence,
    and suggested marks.
5.  The teacher can edit marks and approve the final result.
6.  Approved marks and criterion-wise comments are published to
    students.
7.  A teacher analytics dashboard presents:
    -   Exam- and question-wise analysis.
    -   Mark distribution.
    -   Review statistics, including routine versus priority reviews.

## Architecture at a Glance

``` text
Teacher / Exam Setup
        |
        +--> Questions + Maximum Marks
        +--> LLM-assisted Rubric --> Teacher Approval
        +--> Reference Answers / Notes
                    |
                    v
       Scanned Answer Sheet (PDF / Image)
                    |
             PyMuPDF Rendering
                    |
          OpenCV Preprocessing
                    |
           PaddleOCR Recognition
                    |
         Quality / Confidence Check
              /           \
          Retry         Manual Review
              \           /
               OCR Text Verification
                    |
       Preserve Original + Corrected Text
                    |
        Question-wise Answer Segmentation
                    |
          Verified Student Answer
                    |
      Sentence Transformer Embeddings
                    |
       Qdrant Retrieval (RAG Context)
                    |
          Gemini / Groq Evaluation
                    |
       Backend Validation + Mark Limits
                    |
       Review Priority (LLM + Rules)
                    |
          Teacher Review / Approval
                    |
          Publish Results + Analytics
```

## Technology Stack

  -----------------------------------------------------------------------
  Layer                   Technologies            Responsibility
  ----------------------- ----------------------- -----------------------
  Frontend                Next.js, React,         Teacher-facing
                          Tailwind CSS            application and
                                                  result/review
                                                  interfaces

  Backend                 Python, FastAPI         APIs, workflow
                                                  orchestration,
                                                  evaluation validation

  Database                PostgreSQL, SQLAlchemy, Persistent application
                          Alembic                 data and schema
                                                  migrations

  Vector database         Qdrant                  Storage and retrieval
                                                  of embedded
                                                  rubric/reference chunks

  PDF processing          PyMuPDF                 PDF page rendering and
                                                  document handling

  Image processing        OpenCV                  Image cleanup,
                                                  deskewing, denoising,
                                                  and contrast
                                                  enhancement

  OCR                     PaddleOCR               Text detection,
                                                  recognition, bounding
                                                  boxes, and confidence

  Embeddings              Sentence Transformers   Semantic embeddings for
                          (`all-MiniLM-L6-v2`)    retrieval

  LLM                     Gemini API / Groq API   Rubric assistance, text
                                                  verification
                                                  assistance, and answer
                                                  evaluation

  Testing                 Pytest                  Backend and workflow
                                                  testing

  Charts                  Recharts                Teacher analytics
                                                  visualizations
  -----------------------------------------------------------------------

## Key Design Decisions

-   **Teacher-approved rubric:** Evaluation is anchored to criteria and
    mark allocations approved by a teacher.
-   **Human verification after OCR:** OCR output is checked before it
    becomes the input to evaluation.
-   **Preserve OCR provenance:** Original OCR text and corrected text
    are stored separately.
-   **Question-wise evaluation:** Answers are segmented and evaluated
    against the corresponding question and maximum marks.
-   **RAG-grounded evaluation:** Relevant reference answers and rubric
    chunks are retrieved to provide context to the LLM.
-   **Validated marks:** Backend logic enforces configured mark limits
    and calculates totals.
-   **Risk-based review:** OCR confidence, missing evidence,
    contradictions, and uncertainty help prioritize teacher attention.
-   **Teacher owns final marks:** Suggested marks are not published as
    final until reviewed and approved.

## Explicitly Out of Scope in This Workflow

-   **Random Forest:** The diagram explicitly excludes Random Forest; it
    is not used anywhere in the described pipeline.
-   **Similarity-only scoring:** Embedding similarity is used as a
    supporting signal, not as a direct marks formula.
-   **Unreviewed automatic finalization:** Final marks require teacher
    review and approval.

## Initial Repository Structure (Proposed)

The diagram defines system responsibilities and technologies, but does
not prescribe exact source-code filenames. The following is a suggested
starting structure, not a claim about an existing implementation.

``` text
evalsense-ai/
├── frontend/                 # Next.js + React + Tailwind application
├── backend/
│   ├── app/
│   │   ├── api/              # FastAPI routes
│   │   ├── services/
│   │   │   ├── pdf/           # PDF rendering and page handling
│   │   │   ├── preprocessing/ # OpenCV image processing
│   │   │   ├── ocr/           # PaddleOCR integration
│   │   │   ├── verification/  # OCR text correction and verification
│   │   │   ├── segmentation/  # Question-wise answer segmentation
│   │   │   ├── rag/           # Chunking, embeddings, and Qdrant retrieval
│   │   │   ├── evaluation/    # LLM evaluation and output validation
│   │   │   └── review/        # Review-priority rules
│   │   ├── models/            # Database and request/response models
│   │   └── main.py
│   ├── tests/
│   └── migrations/
├── docs/
└── README.md
```

## Development Status

This README captures the workflow and intended architecture shown in the
project diagram. It is an initial project document, not a statement that
every component is already implemented or production-ready.

Implementation details that should be documented as the project develops
include:

-   Exact API endpoints and request/response schemas.
-   Database entities and relationships.
-   Qdrant collection configuration and embedding metadata.
-   OCR confidence thresholds and retry policy.
-   Text correction and teacher-verification rules.
-   LLM prompts, structured output schema, and error handling.
-   Mark calculation and review-priority rules.
-   Authentication, authorization, file storage, and deployment
    configuration.
-   Test coverage and measured OCR/evaluation performance.

## Setup

Installation and run commands are intentionally not specified yet
because the diagram does not define dependency versions,
environment-variable names, database configuration, or deployment
settings. Add verified instructions here when the repository
implementation is established.

## Responsible Evaluation

EvalSense AI is intended to assist teachers, not replace their judgment.
OCR mistakes, incomplete handwriting recognition, retrieval errors, and
LLM evaluation errors can affect suggested marks. The workflow therefore
includes text verification, evidence visibility, mark validation,
priority review, and teacher approval before publication.
