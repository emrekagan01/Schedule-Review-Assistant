# DCMA Schedule Review Assistant

A domain-specific AI project that reviews **Primavera P6** or **MS Project** schedule exports and comments on:

- DCMA-style schedule quality issues
- Total Float patterns
- Critical path health
- Open ends
- Constraint usage
- Long duration activities
- Relationship mix and lag usage

This project is designed as a **portfolio-grade MVP**:
- **Python** does the structured checks and metrics.
- **RAG** retrieves best-practice guidance from your own project controls knowledge base.
- **LLM** turns findings into a readable review report.

## What this project is and is not

This is **not** a full production schedule parser for every PDF layout.
It is an **MVP for text/table-based schedule PDFs**, especially exports that preserve table structure.

For more reliable diagnostics in later versions, you should support:
- Excel
- CSV
- XML / XER

## Project structure

```text
DCMA Schedule Review Assistant/
├── data/
│   ├── knowledge_base/        # Put DCMA / planning guide PDFs here
│   └── schedules/             # Put P6 / MSP schedule PDFs here
├── graph/
│   ├── chains/
│   │   └── generation.py
│   ├── nodes/
│   │   ├── parse_schedule.py
│   │   ├── retrieve_guidance.py
│   │   ├── run_checks.py
│   │   └── write_report.py
│   ├── graph.py
│   └── state.py
├── parser/
│   └── pdf_schedule_parser.py
├── rules/
│   └── dcma_checks.py
├── utils/
│   └── config.py
├── ingestion.py
├── main.py
├── requirements.txt
├── .env.example
└── README.md
```

## How it works

```text
Upload schedule PDF
    ↓
Parse activity table from PDF
    ↓
Run rule-based checks in Python
    ↓
Retrieve relevant planning / DCMA guidance from vector DB
    ↓
Generate schedule review with an LLM
```

## Setup

### 1. Create virtual environment

```bash
python -m venv .venv
```

Activate it:

**Windows (PowerShell)**
```bash
.venv\Scripts\Activate.ps1
```

**macOS / Linux**
```bash
source .venv/bin/activate
```

### 2. Install requirements

```bash
pip install -r requirements.txt
```

### 3. Create `.env`

Copy `.env.example` to `.env` and add your OpenAI key.

### 4. Add your knowledge base documents

Put PDFs into:

```text
data/knowledge_base/
```

Good examples:
- DCMA scheduling guide PDFs
- project controls best practice notes
- earned value reference notes
- your own Primavera / delay analysis notes

### 5. Build the vector database

```bash
python ingestion.py
```

### 6. Add a schedule PDF

Put a P6 or MSP schedule export PDF into:

```text
data/schedules/
```

### 7. Run the review

```bash
python main.py --schedule data/schedules/your_file.pdf
```

Optional custom question:

```bash
python main.py --schedule data/schedules/your_file.pdf --question "Review this schedule for DCMA issues and explain the critical path quality."
```

## Example output

The assistant will produce a report like:

- Number of parsed activities
- Critical activity count
- Negative float count
- Open ends
- Hard constraints
- Long durations
- Relationship mix observations
- Recommendations and risks

## Current limitations

- PDF parsing is heuristic, not universal.
- If the PDF is scanned or visually complex, results may be weak.
- Relationship parsing depends on text quality in predecessor/successor fields.
- This MVP works best when the schedule export keeps visible columns like:
  - Activity ID
  - Activity Name
  - Start
  - Finish
  - Total Float
  - Predecessors
  - Successors
  - Constraint Type
  - Original Duration

## Next upgrades you should build later

1. Excel / CSV support
2. XML / XER support
3. Source citations in the final report
4. Streamlit UI
5. PDF report export
6. Time-phased earned value checks
7. More complete DCMA-14 scoring

## Portfolio note

This project shows how to combine:
- domain knowledge in project controls
- structured Python checks
- RAG retrieval
- LLM-generated explanation

That combination is far stronger than a generic “chat with PDF” project.
