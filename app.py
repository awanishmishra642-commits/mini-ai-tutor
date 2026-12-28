"""Mini AI Tutor - web version.

Same flow as tutor.py (topic -> ELI5 -> detail -> 3 quiz -> score),
but in the browser. Uses only Python's built-in http.server, so there
is nothing to install: run `python3 app.py` and open
http://localhost:8000

The page talks to two small JSON endpoints:
- GET  /api/topics           -> list of topic names
- POST /api/topic  {name}    -> ELI5 + detail + quiz for that topic
Scoring happens in the page, same feedback text as the CLI version.
"""

import json
import os
from http.server import BaseHTTPRequestHandler, HTTPServer

from topics import TOPICS

PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Mini AI Tutor</title>
<style>
  body { font-family: sans-serif; max-width: 640px; margin: 40px auto; padding: 0 16px; }
  button { padding: 8px 16px; margin: 4px; cursor: pointer; }
  .card { border: 1px solid #ccc; border-radius: 8px; padding: 16px; margin: 16px 0; }
  .correct { color: green; } .wrong { color: #c00; }
</style>
</head>
<body>
<h1>Mini AI Tutor</h1>
<p>Pick a topic to start learning:</p>
<div id="topics"></div>
<div id="lesson"></div>
<script>
let quiz = [], score = 0, current = 0;

async function loadTopics() {
  const names = await (await fetch('/api/topics')).json();
  document.getElementById('topics').innerHTML =
    names.map(n => `<button onclick="start('${n}')">${n}</button>`).join('');
}

async function start(name) {
  const t = await (await fetch('/api/topic', {
    method: 'POST', headers: {'Content-Type': 'application/json'},
    body: JSON.stringify({name})
  })).json();
  quiz = t.quiz; score = 0; current = 0;
  document.getElementById('lesson').innerHTML = `
    <div class="card"><h2>${t.title}</h2>
    <h3>Simple version (ELI5)</h3><p>${t.eli5}</p>
    <h3>Detailed explanation</h3>
    <ul>${t.detail.map(d => `<li>${d}</li>`).join('')}</ul></div>
    <div id="quiz"></div>`;
  showQuestion();
}

function showQuestion() {
  const box = document.getElementById('quiz');
  if (current >= quiz.length) {
    box.innerHTML = `<div class="card"><h3>Final score: ${score}/3</h3>
      <p>${score === 3 ? 'Perfect score - you have got this topic down.'
        : score >= 1 ? 'Good start - one more read and you will nail it.'
        : 'No worries - learning starts with trying.'}</p></div>`;
    return;
  }
  const q = quiz[current];
  box.innerHTML = `<div class="card"><h3>Q${current + 1}. ${q.question}</h3>` +
    q.options.map((o, i) =>
      `<button onclick="answer(${i})">${o}</button>`).join('') +
    `<p id="feedback"></p></div>`;
}

function answer(i) {
  const q = quiz[current];
  const fb = document.getElementById('feedback');
  if (q.options[i] === q.answer) {
    score++;
    fb.innerHTML = `<span class="correct">Correct! ${q.why}</span>`;
  } else {
    fb.innerHTML = `<span class="wrong">Not quite. Correct answer: ${q.answer}. ${q.why}</span>`;
  }
  current++;
  setTimeout(showQuestion, 1800);
}

loadTopics();
</script>
</body>
</html>"""


class Handler(BaseHTTPRequestHandler):
    def send_json(self, data):
        body = json.dumps(data).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/api/topics":
            self.send_json([t["title"] for t in TOPICS.values()])
        else:
            body = PAGE.encode()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

    def do_POST(self):
        length = int(self.headers.get("Content-Length", 0))
        data = json.loads(self.rfile.read(length) or b"{}")
        name = str(data.get("name", "")).lower()
        for key, topic in TOPICS.items():
            if name in key or key in name or name in topic["title"].lower():
                self.send_json(topic)
                return
        self.send_response(404)
        self.end_headers()

    def log_message(self, *args):
        pass  # keep the terminal quiet


if __name__ == "__main__":
    # Locally this is localhost:8000; on a host, PORT/HOST come from env.
    port = int(os.environ.get("PORT", "8000"))
    host = os.environ.get("HOST", "0.0.0.0")
    print(f"Mini AI Tutor running at http://{host}:{port}  (Ctrl+C to stop)")
    try:
        HTTPServer((host, port), Handler).serve_forever()
    except KeyboardInterrupt:
        print("\nBye! Keep learning.")
