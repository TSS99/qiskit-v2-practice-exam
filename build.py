"""Generate README.md (questions) and ANSWERS.md (key + explanations) from exam.py."""
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(HERE))
import exam  # noqa: E402

CODE = re.compile(r"[^\s(]+\(.*\)[^\s]*|[\w.\[\]]+ = .+|\{.*\}|.*;|[A-Za-z_]\w*(\.[\w\[\]]+)+")


def opts(q):
    out = []
    for k, v in sorted(q["options"].items()):
        if "\n" in v:
            out.append(f"- **{k}.**\n  ```python\n" + "\n".join("  " + l for l in v.splitlines()) + "\n  ```")
        else:
            out.append(f"- **{k}.** `{v}`" if CODE.fullmatch(v) else f"- **{k}.** {v}")
    return "\n".join(out)

head = """# Qiskit v2.x Certification Practice Exam

30 multiple choice questions for the **IBM Certified Quantum Computation using Qiskit v2.x Developer, Associate** exam,
mapped to the 8 topic areas of the official exam syllabus.

* One correct answer per question. Try them without running code first, then check [ANSWERS.md](ANSWERS.md).
* Every answer is checked by running code: `exam.py` holds each question with a check, and `verify.py` runs them all
  (last run: all 30 pass on Qiskit 2.6.3 and qiskit-ibm-runtime 0.52.1). Two questions also rest on IBM Quantum documentation, cited in the answer key.

```bash
pip install -r requirements.txt
python verify.py
```

| Section | Questions |
|---|---|
"""
secs = []
for q in exam.QUESTIONS:
    if q["section"] not in secs:
        secs.append(q["section"])
rows, body, n = [], [], 0
for s in secs:
    qs = [q for q in exam.QUESTIONS if q["section"] == s]
    rows.append(f"| {s} | {n + 1} to {n + len(qs)} |")
    body.append(f"\n## {s}\n")
    for q in qs:
        n += 1
        code = f"\n```python\n{q['code']}\n```\n" if q["code"] else ""
        body.append(f"### Question {n}\n\n{q['stem']}\n{code}\n{opts(q)}\n")
(HERE / "README.md").write_text(head + "\n".join(rows) + "\n" + "\n".join(body), encoding="utf-8")

key = ["# Answer key\n", "| # | Answer |", "|---|---|"]
key += [f"| {i} | {q['answer']} |" for i, q in enumerate(exam.QUESTIONS, 1)]
key.append("\n## Explanations\n")
for i, q in enumerate(exam.QUESTIONS, 1):
    key.append(f"**{i}. {q['answer']}.** {q['explain']}\n")
(HERE / "ANSWERS.md").write_text("\n".join(key), encoding="utf-8")
print("README.md and ANSWERS.md written,", len(exam.QUESTIONS), "questions")
