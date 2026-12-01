# Cloud Before Code

> **Most cloud courses start with infrastructure diagrams and pricing tiers. Learners quit before they understand why any of it matters.**
>
> Cloud Before Code flips that order. You start with a business problem you can already understand — and you work toward the solution in plain language. The cloud vocabulary names what you just figured out.

---

## The Core Idea

Every technical term in cloud computing exists because a real business needed to solve a real problem.

This curriculum introduces each concept as a **business decision first** — then and only then gives it its technical name. By the time you read the definition, you've already reasoned your way to needing it.

That is what "Cloud Before Code" means.

---

## What You Walk Away With

After completing all eight lessons, you will be able to:

- **Explain cloud storage** — distinguish object storage from a database and justify which a business should use, in both plain and technical language
- **Explain compute options** — describe virtual machines, containers, and serverless in plain English, compare their trade-offs, and correct the most common serverless misconception
- **Explain networking** — trace a request through DNS, HTTP, and an API in plain language and with correct vocabulary
- **Explain scaling** — describe what a load balancer does and identify when adding instances won't solve the problem
- **Explain identity and access** — tell the difference between authentication and authorization, build a permissions table from a business policy, and define IAM and least privilege in your own words
- **Explain release pipelines** — describe a CI/CD pipeline and distinguish continuous delivery from continuous deployment
- **Explain monitoring** — separate observations from conclusions using metrics, logs, and alerts
- **Speak two languages** — after every lesson, explain the same concept to a nontechnical business owner *and* to a technical teammate

No coding. No cloud account. No software installation. Everything works on paper.

---

## Who This Is For

| You are… | This is for you if… |
|---|---|
| **A beginner learner** | You want cloud literacy without being thrown into jargon first |
| **A nontechnical adult** | You need to work alongside engineers but have no CS background |
| **An instructor** | You want a ready-to-use, activity-based unit that needs no setup and costs nothing |

---

## How the Curriculum Works

Learners follow **LunchRush** — a fictional food-ordering business — through eight real operational challenges. Each challenge grows more complex as the business scales.

Every lesson runs the same five-step sequence:

1. **Opening story** — the business hits a problem, described in plain language only
2. **Exploratory task** — learners attempt to describe or choose a solution before seeing any technical vocabulary
3. **Terminology** — definitions are introduced *after* the learner has already reasoned toward needing them
4. **Activity** — a hands-on worksheet or sorting task anchors the vocabulary to the scenario
5. **Explain it twice** — learners explain the solution once without jargon (to Jordan, the business owner) and once with correct vocabulary (to Alex, the technical helper)

A **jargon journal** tracks every term across all lessons. Each entry captures the technical definition, the learner's own words, the LunchRush use case, the limits of any analogy used, and one open question.

---

## Lesson Status

All eight lessons are fully available in the web app — story, vocabulary, activity, explain-it-twice prompts, and three exit questions each. The table below reflects the status of the **written instructor guide** in `docs/`.

| # | Challenge | Web app | Instructor guide |
|---|---|---|---|
| 1 | What Does Our Online Business Need? | ✓ Complete | Outline |
| **2** | **Where Should Our Information Go?** | ✓ Complete | **Full script ✓** |
| **3** | **How Will Our Application Run?** | ✓ Complete | **Full script ✓** |
| 4 | How Does an Order Travel? | ✓ Complete | Outline |
| 5 | What Happens During the Lunch Rush? | ✓ Complete | Outline |
| **6** | **Who Can Change What?** | ✓ Complete | **Full script ✓** |
| 7 | How Do We Release an Update? | ✓ Complete | Outline |
| 8 | Why Are Orders Slow? | ✓ Complete | Outline |

---

## Start Here

### As a learner or instructor:

1. Open [`docs/instructor-guide.md`](docs/instructor-guide.md) for the lesson you want to teach — it contains the full script, activity instructions, and answer keys
2. Print or share [`docs/learner-workbook.md`](docs/learner-workbook.md) with students — it has all worksheets with no answer keys
3. Run the five-step sequence; no software or accounts needed

### As an evaluator or reviewer:

| Document | What it answers |
|---|---|
| [`docs/project-overview.md`](docs/project-overview.md) | Full abstract, learning objectives, scope, and design rationale |
| [`docs/curriculum-map.md`](docs/curriculum-map.md) | All eight lessons at a glance |
| [`docs/assessments-and-answer-keys.md`](docs/assessments-and-answer-keys.md) | Pre/post-tests, rubric, and feedback survey |
| [`presentation/slide-content-and-speaker-notes.md`](presentation/slide-content-and-speaker-notes.md) | 10-slide deck with speaker notes |
| [`presentation/five-minute-demo-script.md`](presentation/five-minute-demo-script.md) | Live demo script using Lesson 6 |

---

## Project Status

This is a college class project. All eight lessons are fully implemented in the web app. Three lessons have complete instructor scripts in `docs/`; the remaining five are concise teaching outlines.

- Technical definitions throughout the materials are marked `[DRAFT — verify against official documentation]`. Cross-check against provider-neutral sources (NIST SP 800-145, CNCF glossary) before classroom use.
- Pilot data tables in `evaluation/` are blank templates — they must be filled from actual volunteers, not invented data.
- The submission proposal uses future tense for work and evaluation that has not yet occurred.

---

## Running the Web App

The interactive web app requires **Python 3.11+** and a locally running [Ollama](https://ollama.com) instance for the feedback features. The curriculum itself works without the app — see the [paper-based instructions](#start-here) above.

### 1. Install dependencies

```bash
cd app
pip install -r requirements.txt
```

### 2. Configure environment variables

```bash
cp app/.env.example app/.env
# Edit app/.env and set SECRET_KEY and SHARED_PASSWORD
```

Generate a secure `SECRET_KEY`:
```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

### 3. Set up Ollama (required for answer feedback)

Install Ollama from [ollama.com](https://ollama.com), then pull the model:
```bash
ollama pull llama3.2:1b
```

Ollama must be running on `http://localhost:11434` before starting the app. Feedback features degrade gracefully if Ollama is unavailable — the curriculum still works, but probe ranking and answer-checking will not function.

### 4. Start the server

```bash
cd app
SECRET_KEY=$(grep SECRET_KEY .env | cut -d= -f2) \
SHARED_PASSWORD=$(grep SHARED_PASSWORD .env | cut -d= -f2) \
uvicorn main:app --reload
```

Or if you use a tool like [`python-dotenv`](https://pypi.org/project/python-dotenv/), load `.env` before launching. Open `http://localhost:8000` and log in with the password you set.

---

## Repository Layout

```
cloud-before-code/
├── app/
│   ├── main.py           # FastAPI application
│   ├── database.py       # SQLAlchemy models + seed data
│   ├── ai.py             # Ollama integration for answer feedback
│   ├── requirements.txt
│   ├── .env.example      # copy to .env and fill in values
│   ├── static/
│   └── templates/
├── docs/
│   ├── project-overview.md
│   ├── curriculum-map.md
│   ├── instructor-guide.md
│   ├── learner-workbook.md
│   ├── assessments-and-answer-keys.md
│   ├── pilot-evaluation-plan.md
│   ├── submission-proposal.md
│   ├── sources-and-verification.md
│   └── production-checklist.md
├── presentation/
│   ├── slide-content-and-speaker-notes.md
│   └── five-minute-demo-script.md
└── evaluation/
    ├── pilot-results-template.csv
    └── feedback-summary-template.md
```

---

*All business names, characters, and scenarios are fictional. No real business data is used.*
