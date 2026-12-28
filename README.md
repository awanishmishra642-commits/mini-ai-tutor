# Mini AI Tutor

A small command-line teaching agent built for the GEMINI AI Agent
Development Intern assignment.

## What it does

1. You pick a topic (Photosynthesis, Fractions, Newton's Laws, The Water Cycle, Electricity Basics, or The Solar System).
2. It explains the topic in simple words first (ELI5 style).
3. Then it gives a detailed, point-wise explanation.
4. It asks 3 quiz questions, one at a time.
5. Every answer gets instant feedback: correct or not, and why.
6. At the end it shows your final score out of 3.

## How to run

No installation needed - only Python 3.

Web version (browser):

```bash
python3 app.py
# then open http://localhost:8000
```

Pick a topic, read the simple and detailed explanations, and click
answers in the quiz. `app.py` uses only Python's built-in
`http.server`, with two small JSON endpoints (`/api/topics`,
`/api/topic`), so it deploys anywhere Python runs - set the start
command to `python3 app.py` (the port is 8000 locally; on a host,
the app reads the host's `PORT` env var and binds `0.0.0.0`, so it deploys as-is; `render.yaml` is included for Render).

CLI version (terminal):

```bash
python3 tutor.py
```

Type a topic name, press Enter to move from the simple explanation to
the detailed one, and answer quiz questions by typing 1, 2 or 3.
Type `quit` to exit.

## Design

- `topics.py` holds only data: for each topic, the ELI5 text, the
  detailed points, and 3 quiz questions with answers and reasons.
- `tutor.py` holds only the flow: pick a topic, explain, quiz, score.
  Each function does one job (`pick_topic`, `explain`, `run_quiz`,
  `main`).

Data and flow are kept separate on purpose. The assignment allows mock
logic, so explanations come from `topics.py` instead of an LLM API.
Adding a new topic means adding one entry to `topics.py` - the tutor
code does not change. The same separation means a real LLM API could
later replace the data source without changing the flow.

## What I would improve with more time

- Connect a real LLM API so the tutor can explain any topic the user
  types, not only the six built-in ones, and generate fresh quiz
  questions each session.
- Make it adaptive: if the user answers wrong, re-explain that part in
  simpler words and ask a follow-up question before moving on.
- Add session memory so the tutor remembers past scores per topic and
  suggests revising weak topics first.
- Add difficulty levels (easy/medium/hard) for the quiz questions.
