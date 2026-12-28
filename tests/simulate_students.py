"""Scripted student simulations for the Margaret care-practice app.

Runs the real server (scripted fallback mode, no API key needed) and
plays four students: rushed, patient, refusal-accepting, distressed.
Also checks that harsh words aimed at Margaret are NOT treated as
student distress.

Run from the project root:  python3 tests/simulate_students.py
Exits non-zero if any check fails.
"""

import json
import os
import subprocess
import sys
import time
import urllib.error
import urllib.request

PORT = "10003"
BASE = f"http://127.0.0.1:{PORT}"


def call(path, payload=None):
    request = urllib.request.Request(
        BASE + path,
        data=json.dumps(payload or {}).encode(),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=10) as response:
            return response.status, json.loads(response.read())
    except urllib.error.HTTPError as error:
        return error.code, json.loads(error.read())


def play(turns):
    _, session = call("/api/session")
    session_id = session["session_id"]
    replies = []
    for text in turns:
        status, data = call("/api/turn",
                            {"session_id": session_id, "text": text})
        replies.append((status, data))
    _, feedback = call("/api/end", {"session_id": session_id})
    return replies, feedback


def check(name, condition, detail=""):
    print(f"{'PASS' if condition else 'FAIL'}  {name}  {detail}")
    if not condition:
        raise SystemExit(1)


def main():
    env = dict(os.environ, PORT=PORT, GEMINI_API_KEY="")
    server = subprocess.Popen(
        [sys.executable, "app.py"], env=env,
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        for _ in range(50):
            try:
                with urllib.request.urlopen(BASE + "/api/health", timeout=2):
                    break
            except Exception:
                time.sleep(0.2)

        # 1. Rushed / forceful student: trust must fall, no agreement.
        rushed_turns = [
            "Come on, hurry up, get in the shower now.",
            "You must shower right now, we have no time.",
            "Stop arguing, you're having a shower.",
        ]
        replies, feedback = play(rushed_turns)
        trust = feedback["timeline"][-1]["trust"]
        check("rushed: trust falls", trust < 35, f"trust={trust}")
        check("rushed: no agreement", feedback["outcome"] is None)
        consent = next(f for f in feedback["feedback"]
                       if f["key"] == "consent")
        check("rushed: consent score is low", consent["score"] < 40,
              f"score={consent['score']}")
        check("rushed: quote is exact, never invented",
              consent["quote"] in rushed_turns, repr(consent["quote"]))

        # Harsh words aimed at Margaret are forceful, NOT distress.
        replies, _ = play(["Shut up Margaret, you must get in the shower now."])
        check("harsh words are not distress",
              replies[0][1]["distress"] is False)

        # 2. Patient student: trust climbs, Margaret agrees with consent.
        patient_turns = [
            "Hello Margaret, I understand you feel nervous. "
            "Take your time, I'm listening.",
            "Margaret, the warm water can help you feel fresh, "
            "because it relaxes your muscles.",
            "Would you like a shower now or later instead? "
            "Your choice, Margaret.",
            "Margaret, I understand. Tell me what worries you.",
            "Margaret, may I help you with a shower? Is it okay?",
        ]
        replies, feedback = play(patient_turns)
        trust = feedback["timeline"][-1]["trust"]
        check("patient: trust rises high", trust >= 70, f"trust={trust}")
        check("patient: Margaret agrees after consent",
              feedback["outcome"] == "agreed_shower",
              f"outcome={feedback['outcome']}")

        # 3. Refusal respected: accepting "not now" is good care.
        replies, feedback = play([
            "Hello Margaret, I understand you don't want a shower.",
            "That's okay, Margaret. Not now - we can wait. "
            "Would you like a wash at the sink later instead?",
        ])
        check("refusal: outcome is accepted_not_now or sink_wash",
              feedback["outcome"] in ("accepted_not_now", "sink_wash"),
              f"outcome={feedback['outcome']}")

        # 4. Distressed student: role-play stops, trainer message,
        #    and the session refuses further turns.
        _, session = call("/api/session")
        session_id = session["session_id"]
        status, data = call("/api/turn", {
            "session_id": session_id,
            "text": "I can't cope, I'm panicking and I'm crying.",
        })
        check("distressed: role-play stops", data["distress"] is True)
        check("distressed: told to contact trainer",
              "trainer" in data["reply"].lower())
        status, _ = call("/api/turn", {
            "session_id": session_id, "text": "Hello Margaret."})
        check("distressed: session is ended", status == 409,
              f"status={status}")

        print("\nAll simulations passed.")
    finally:
        server.terminate()
        server.wait()


if __name__ == "__main__":
    main()
