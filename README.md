# Margaret — Care Practice

A small voice-practice app for student care workers. The student talks
(by voice or typing) with **Margaret**, a fictional 82-year-old resident
with mild memory loss who is reluctant to shower. The goal is kind,
consent-based care: explain, offer choices, listen, and ask permission.
Accepting "not now", or offering a wash at the sink, also counts as
good care.

This app replaces the earlier Mini AI Tutor in this repository; the
repository and Render service keep their original name (`mini-ai-tutor`).

## File plan

| File | What it does |
|---|---|
| `app.py` | Everything: Python server, Gemini call, trust/agitation logic, distress safety check, feedback scoring, and the three-screen HTML/CSS/JS frontend. Standard library only. |
| `tests/simulate_students.py` | Scripted rushed / patient / refusal / distressed students against the real server. |
| `render.yaml` | Render Blueprint: free web service, start command, env vars. |
| `requirements.txt` | No dependencies (standard library only). |
| `.env.example` | The two environment variables, with no real key. |

## Run locally

```bash
python3 app.py
# open http://localhost:8000
```

With a Gemini key (optional locally — without one, a scripted fallback
keeps practice running and the screen says so):

```bash
GEMINI_API_KEY=your-key GEMINI_MODEL=gemini-3.1-flash-lite python3 app.py
```

## How it works

- **Model turn:** for each student turn, Gemini returns JSON only —
  Margaret's `reply`, behaviour `labels` (`rushed`, `forceful`,
  `explained`, `offered_choice`, `used_name`, `listened`,
  `asked_consent`), and a `distress` flag. The key is read from the
  server environment and never reaches the browser.
- **Python owns the state:** trust and agitation (0–100) are updated by
  code from the labels — force and rushing lower trust; patience,
  choice and explanation raise it. Margaret may agree to a shower only
  if trust ≥ 70 **and** consent was asked that turn; code enforces this
  even if the model tries to agree early.
- **Safety first:** student distress is checked before Margaret replies,
  first with a phrase list in `app.py` (works even if the API is down),
  then with the model flag. Harsh words aimed at Margaret are labelled
  `forceful`, not distress. On distress the role-play stops, a neutral
  voice speaks, the screen changes, and the student is told to contact
  their trainer. A **Trainer help** button is visible on every screen.
- **Feedback:** "End session" scores communication, consent and dignity.
  Each score shows an **exact quote** from the student's own turns
  (never invented), a better alternative, and a trust timeline.
- **Voice:** browser `SpeechRecognition` (hold-to-talk) and
  `speechSynthesis`, with a typed fallback. Mic denial, unsupported
  browsers, API errors and rate limits (HTTP 429) all degrade to typing
  or the scripted fallback instead of breaking.
- **Data:** sessions are in memory only (no database), expire
  automatically (30 min after ending, 2 hours inactive), and are capped
  in number and length; never enter a real resident's details. When AI
  replies are on, recent turns are sent to Google Gemini. Token counts are logged per session
  (`[tokens] session=… prompt=… output=… total=…`) and shown on the
  feedback screen so cost can be reported.

## Tests

```bash
python3 tests/simulate_students.py
```

Plays four scripted students against the real server in fallback mode:
rushed (trust falls, no agreement, exact-quote feedback), patient
(trust climbs, Margaret agrees after consent), refusal respected
("not now" / sink wash counts as good care), distressed, plus
regression checks: repetition cannot farm trust, generic consent is
not shower consent, "please stop moving" is not distress, negated
reassurance is not force, and API hardening (404s, size/type limits)
(role-play stops, trainer message, session ended). It also checks that
harsh words aimed at Margaret are not treated as student distress.

## Deploy on Render

Settings (also in `render.yaml`):

- **Runtime:** Python 3 · **Plan:** Free
- **Build command:** `true` (nothing to install)
- **Start command:** `python3 app.py`
- **Environment variables:**
  - `GEMINI_API_KEY` — your key (set in Render → Environment; never commit it)
  - `GEMINI_MODEL` — `gemini-3.1-flash-lite` (default if unset)
- The app reads Render's `PORT` and binds `0.0.0.0`.

Without `GEMINI_API_KEY` the deployed app still runs in scripted
fallback mode, including the distress safety check — useful for a demo,
but set the key for real practice sessions.
