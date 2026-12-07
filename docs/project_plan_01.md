# AI Mock Interview Platform: Project Plan

**Status:** Planning (pre-development)
**Based on:** PRD Draft v0.1
**Goal of the project:** Build a working AI-powered mock interview platform, and learn how to build real LLM applications along the way.

---

## 1. What we are building

A web app where a candidate uploads a PDF resume and pastes a job description. An AI interviewer then asks personalized technical interview questions, one at a time. The candidate can pause and resume. Feedback and scoring are shown at the end, not during the interview.

**How the AI is used:** an LLM (accessed through an API) does the reading, writing, and judging. Our own code keeps state, decides what happens next, and connects the steps. The LLM has no memory between calls, so our code must keep track of the interview.

---

## 2. Decisions made

| Topic | Decision |
|---|---|
| Interview format | Text-based answers only |
| Resume format | PDF only |
| Interview duration | No user-selected duration (internal fixed question count) |
| Interview type | Technical only (behavioral later) |
| Feedback timing | Shown at the end of the interview |
| Pause and resume | Supported |
| Accounts / login | None for now |
| RAG | Deferred, future enhancement |
| Frontend | React |
| Backend | FastAPI (Python) |
| AI workflow | LangGraph |
| Database | Postgres |
| LLM provider | Not final. No API key yet; start with a free tier (Gemini free tier is the first candidate). Keep all model calls behind one function so the provider is easy to switch |

---

## 3. User flow

1. Candidate uploads a PDF resume and pastes a job description.
2. System extracts skills, experience level, and required technologies from both.
3. System creates a short interview plan (topics and number of questions).
4. Candidate reviews the plan and starts the interview.
5. Interview loop: AI asks a question, candidate answers, answer is saved, repeat until the planned questions are done. Candidate can pause at any time.
6. Interview finishes. A summary is shown (full scoring and report come in a later phase).

Since there are no accounts, each interview gets a long random session ID. The URL contains it (`/interview/<id>`), and opening that link resumes the session.

---

## 4. Screens

1. **Setup:** resume upload, job description box, "Create my interview" button, input validation.
2. **Interview plan:** topics and question counts, "Start interview" and "Go back".
3. **Interview:** current question, answer box, Submit, progress ("Question 3 of 7"), Pause (shows resume link). No scores shown.
4. **Finish:** completion message and summary, "Start a new interview".

---

## 5. Architecture

| Layer | Technology | Role |
|---|---|---|
| Frontend | React | The four screens |
| Backend | FastAPI | API endpoints, PDF reading, validation |
| AI workflow | LangGraph | Interview loop, state, pause and resume |
| LLM | Provider API (TBD) | Extraction, planning, question writing, evaluation, report |
| Database | Postgres | App data and LangGraph checkpoints |
| PDF reading | `pypdf` or `pymupdf` | Extract resume text |

### Where the LLM is used

| Step | Uses LLM? |
|---|---|
| Read PDF text | No |
| Extract skills from resume and job description | Yes |
| Create interview plan | Yes |
| Write each question | Yes |
| Score answers (later phase) | Yes |
| Choose next difficulty (later phase) | No, simple rules based on score |
| Final report (later phase) | Yes |
| Save progress, pause and resume | No (LangGraph checkpointer) |

### Why LangGraph

The interview is a stateful loop (ask, wait for answer, save, decide, repeat). LangGraph models it as nodes and edges, holds the state in one object, can pause to wait for the candidate's answer, and checkpoints to Postgres so a paused interview can be resumed.

### Draft database tables

`sessions`, `interview_plans`, `questions`, `answers` (to be designed in detail later).

---

## 6. Build order

1. **Environment setup:** Google AI Studio key in a `.env` file, project folders (`backend/`, `frontend/`), Python virtual environment, first test call to the LLM.
2. **Data models:** define `CandidateProfile`, `InterviewPlan`, `Question`, `Answer` as Pydantic classes.
3. **Extraction and planning in a script:** resume text and job description in, structured profile and plan out.
4. **Interview loop in a script:** terminal-based, questions in plan order.
5. **Move the loop into LangGraph** with saved state in Postgres.
6. **FastAPI endpoints** around the graph.
7. **React screens**, one at a time, matching Section 4.
8. **Pause and resume** through the session link.
9. **Phase 2:** answer evaluation, adaptive difficulty, final report.
10. **Hardening:** error handling and retries for bad LLM output, cost and latency logging, a few test interviews.

---

## 7. Skills this project teaches

- Calling an LLM API from code
- Writing reliable prompts for different roles (extractor, planner, interviewer, grader)
- Getting structured output (JSON matching a schema) from an LLM
- Chaining multiple AI steps into one workflow
- Managing state, persistence, and pause and resume
- Testing a system whose outputs vary

---

## 8. Open items

- [ ] Choose the LLM provider and get an API key (leaning toward Gemini free tier).
- [ ] Confirm whether the first version asks questions in fixed plan order (recommended), or reacts to answers with follow-ups from the start.
- [ ] Decide how to handle interview history without accounts (sessions saved in the browser, or only report links).
- [ ] Decide the internal number of questions per interview.

---

## 9. Future enhancements

- RAG: reference answers for grading, a curated question bank, company-specific preparation
- Behavioral interviews
- Voice-based interviews (speech-to-text and text-to-speech)
- User accounts and progress tracking across interviews
- Coding interview environment
- Downloadable PDF reports