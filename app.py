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
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Mini AI Tutor</title>
<style>
  * { box-sizing: border-box; margin: 0; padding: 0; }
  body {
    font-family: "Segoe UI", system-ui, -apple-system, Roboto, sans-serif;
    background: linear-gradient(135deg, #eef2ff 0%, #fdf4ff 55%, #ecfdf5 100%);
    min-height: 100vh; color: #1e293b; padding: 32px 16px 48px;
  }
  .wrap { max-width: 760px; margin: 0 auto; }
  header { text-align: center; margin-bottom: 28px; }
  .badge {
    display: inline-block; background: #4f46e5; color: #fff; font-size: 12px;
    font-weight: 600; letter-spacing: .08em; text-transform: uppercase;
    padding: 5px 14px; border-radius: 999px; margin-bottom: 14px;
  }
  h1 {
    font-size: 42px; font-weight: 800; letter-spacing: -.02em;
    background: linear-gradient(90deg, #4f46e5, #9333ea, #059669);
    -webkit-background-clip: text; background-clip: text; color: transparent;
  }
  .tagline { color: #64748b; font-size: 16px; margin-top: 8px; }
  .topics { display: grid; grid-template-columns: repeat(3, 1fr); gap: 14px; }
  @media (max-width: 600px) { .topics { grid-template-columns: 1fr; } h1 { font-size: 34px; } }
  .topic {
    background: #fff; border: 2px solid #e2e8f0; border-radius: 18px;
    padding: 22px 14px; cursor: pointer; text-align: center;
    font-size: 16px; font-weight: 700; color: #1e293b;
    box-shadow: 0 2px 10px rgba(15, 23, 42, .05);
    transition: transform .15s, border-color .15s, box-shadow .15s;
  }
  .topic:hover { transform: translateY(-3px); border-color: #a5b4fc;
                 box-shadow: 0 10px 24px rgba(79, 70, 229, .14); }
  .topic.active { border-color: #4f46e5; background: #eef2ff; }
  .topic .icon { font-size: 34px; display: block; margin-bottom: 10px; }
  .topic .sub { display: block; font-size: 12.5px; font-weight: 500;
                color: #94a3b8; margin-top: 5px; }
  .card {
    background: #fff; border-radius: 20px; padding: 28px;
    margin-top: 22px; box-shadow: 0 12px 32px rgba(15, 23, 42, .08);
    animation: rise .35s ease;
  }
  @keyframes rise { from { opacity: 0; transform: translateY(10px); }
                    to { opacity: 1; transform: none; } }
  .card h2 { font-size: 26px; margin-bottom: 18px; }
  .label {
    display: inline-block; font-size: 11.5px; font-weight: 700;
    letter-spacing: .07em; text-transform: uppercase;
    padding: 4px 11px; border-radius: 999px; margin-bottom: 10px;
  }
  .label.eli5 { background: #fef3c7; color: #92400e; }
  .label.detail { background: #dbeafe; color: #1e40af; margin-top: 22px; }
  .label.quiz { background: #ede9fe; color: #5b21b6; }
  .eli5-text { font-size: 17px; line-height: 1.65; }
  ul.detail-list { list-style: none; }
  ul.detail-list li {
    padding: 9px 0 9px 30px; position: relative; line-height: 1.55;
    border-bottom: 1px solid #f1f5f9;
  }
  ul.detail-list li:last-child { border-bottom: none; }
  ul.detail-list li::before {
    content: ""; position: absolute; left: 4px; top: 16px;
    width: 8px; height: 8px; border-radius: 50%;
    background: linear-gradient(135deg, #4f46e5, #9333ea);
  }
  .progress { height: 8px; background: #e2e8f0; border-radius: 999px;
              overflow: hidden; margin: 4px 0 18px; }
  .progress div { height: 100%; border-radius: 999px;
                  background: linear-gradient(90deg, #4f46e5, #9333ea);
                  transition: width .4s ease; }
  .question { font-size: 19px; font-weight: 700; margin-bottom: 16px; line-height: 1.45; }
  .option {
    display: flex; align-items: center; gap: 12px; width: 100%;
    text-align: left; background: #f8fafc; border: 2px solid #e2e8f0;
    border-radius: 14px; padding: 14px 16px; margin-bottom: 10px;
    font-size: 16px; font-weight: 600; color: #1e293b; cursor: pointer;
    transition: border-color .15s, background .15s, transform .1s;
  }
  .option:hover:not(:disabled) { border-color: #a5b4fc; background: #eef2ff; }
  .option:disabled { cursor: default; opacity: .85; }
  .option .letter {
    flex: 0 0 30px; height: 30px; border-radius: 50%; background: #e2e8f0;
    display: flex; align-items: center; justify-content: center;
    font-size: 13px; font-weight: 800; color: #475569;
  }
  .option.right { border-color: #16a34a; background: #f0fdf4; }
  .option.right .letter { background: #16a34a; color: #fff; }
  .option.wrong-pick { border-color: #dc2626; background: #fef2f2; }
  .option.wrong-pick .letter { background: #dc2626; color: #fff; }
  .feedback { display: none; border-radius: 14px; padding: 15px 17px;
              margin-top: 14px; font-size: 15.5px; line-height: 1.55; }
  .feedback.show { display: block; animation: rise .3s ease; }
  .feedback.good { background: #f0fdf4; border: 1.5px solid #86efac; color: #14532d; }
  .feedback.bad { background: #fef2f2; border: 1.5px solid #fca5a5; color: #7f1d1d; }
  .next-btn, .again-btn {
    display: none; margin-top: 18px; border: none; cursor: pointer;
    background: linear-gradient(90deg, #4f46e5, #9333ea); color: #fff;
    font-size: 16px; font-weight: 700; padding: 13px 30px; border-radius: 999px;
    box-shadow: 0 8px 20px rgba(79, 70, 229, .3); transition: transform .15s;
  }
  .next-btn:hover, .again-btn:hover { transform: translateY(-2px); }
  .next-btn.show, .again-btn.show { display: inline-block; }
  .score-box { text-align: center; padding: 10px 0 4px; }
  .score-num { font-size: 64px; font-weight: 800; line-height: 1;
               background: linear-gradient(90deg, #4f46e5, #059669);
               -webkit-background-clip: text; background-clip: text; color: transparent; }
  .score-msg { color: #64748b; font-size: 16px; margin-top: 12px; }
  footer { text-align: center; color: #94a3b8; font-size: 13px; margin-top: 34px; }
</style>
</head>
<body>
<div class="wrap">
  <header>
    <span class="badge">AI Tutor Agent</span>
    <h1>Mini AI Tutor</h1>
    <p class="tagline">Pick a topic — simple explanation first, then the detail, then a quick quiz.</p>
  </header>
  <div class="topics" id="topics"></div>
  <div id="lesson"></div>
  <footer>Built with Python &middot; ELI5 &rarr; Detail &rarr; Quiz &rarr; Score</footer>
</div>
<script>
const ICONS = { 'Photosynthesis': ['\\u{1F331}', 'How plants make food'],
                'Fractions': ['\\u{1F9EE}', 'Parts of a whole'],
                "Newton's Laws of Motion": ['\\u{1F34E}', 'Why things move'],
                'The Water Cycle': ['\\u{1F4A7}', 'Rain, clouds, repeat'],
                'Electricity Basics': ['\\u{26A1}', 'Current, voltage, circuits'],
                'The Solar System': ['\\u{1FA90}', 'Eight planets, one Sun'] };
let names = [], quiz = [], score = 0, current = 0, topicName = '';

async function loadTopics() {
  names = await (await fetch('/api/topics')).json();
  document.getElementById('topics').innerHTML = names.map((n, i) => {
    const [icon, sub] = ICONS[n] || ['\\u{1F4DA}', 'Start learning'];
    return `<button class="topic" id="topic-${i}" onclick="start(${i})">
      <span class="icon">${icon}</span>${n}<span class="sub">${sub}</span></button>`;
  }).join('');
}

async function start(i) {
  topicName = names[i];
  document.querySelectorAll('.topic').forEach((b, j) =>
    b.classList.toggle('active', i === j));
  const t = await (await fetch('/api/topic', {
    method: 'POST', headers: {'Content-Type': 'application/json'},
    body: JSON.stringify({name: topicName})
  })).json();
  quiz = t.quiz; score = 0; current = 0;
  document.getElementById('lesson').innerHTML = `
    <div class="card">
      <h2>${t.title}</h2>
      <span class="label eli5">Simple version (ELI5)</span>
      <p class="eli5-text">${t.eli5}</p>
      <span class="label detail">Detailed explanation</span>
      <ul class="detail-list">${t.detail.map(d => `<li>${d}</li>`).join('')}</ul>
    </div>
    <div id="quiz"></div>`;
  showQuestion();
  document.getElementById('lesson').scrollIntoView({behavior: 'smooth'});
}

function showQuestion() {
  const box = document.getElementById('quiz');
  if (current >= quiz.length) {
    const msg = score === 3 ? 'Perfect score - you have got this topic down.'
      : score >= 1 ? 'Good start - one more read and you will nail it.'
      : 'No worries - learning starts with trying.';
    box.innerHTML = `<div class="card"><div class="score-box">
      <span class="label quiz">Final score</span>
      <div class="score-num">${score}/${quiz.length}</div>
      <p class="score-msg">${msg}</p>
      <button class="again-btn show" onclick="window.scrollTo({top:0,behavior:'smooth'})">
        Try another topic</button>
      </div></div>`;
    return;
  }
  const q = quiz[current];
  box.innerHTML = `<div class="card">
    <span class="label quiz">Quiz &middot; Question ${current + 1} of ${quiz.length}</span>
    <div class="progress"><div style="width:${(current / quiz.length) * 100}%"></div></div>
    <p class="question">${q.question}</p>` +
    q.options.map((o, i) =>
      `<button class="option" id="opt-${i}" onclick="answer(${i})">
         <span class="letter">${'ABC'[i]}</span>${o}</button>`).join('') +
    `<div class="feedback" id="feedback"></div>
     <button class="next-btn" id="next" onclick="next()">Next question &rarr;</button>
     </div>`;
}

function answer(i) {
  const q = quiz[current];
  const fb = document.getElementById('feedback');
  q.options.forEach((o, j) => {
    const btn = document.getElementById('opt-' + j);
    btn.disabled = true;
    if (o === q.answer) btn.classList.add('right');
    else if (j === i) btn.classList.add('wrong-pick');
  });
  if (q.options[i] === q.answer) {
    score++;
    fb.className = 'feedback show good';
    fb.innerHTML = `<b>Correct!</b> ${q.why}`;
  } else {
    fb.className = 'feedback show bad';
    fb.innerHTML = `<b>Not quite.</b> Correct answer: <b>${q.answer}</b>. ${q.why}`;
  }
  const next = document.getElementById('next');
  next.textContent = current === quiz.length - 1 ? 'See my score \\u2192' : 'Next question \\u2192';
  next.classList.add('show');
}

function next() { current++; showQuestion(); }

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
