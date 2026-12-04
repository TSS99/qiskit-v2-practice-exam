"""Run every question's check on the installed Qiskit and record pass/fail in results.json (live page reads it)."""
import json
import pathlib
import subprocess
import sys
import traceback
import warnings

warnings.filterwarnings("ignore")
HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(HERE))
import exam  # noqa: E402

results = {}
out = HERE / "results.json"
for i, q in enumerate(exam.QUESTIONS, 1):
    try:
        exec(compile(q["check"], q["id"], "exec"), {"__name__": "check"})
        results[q["id"]] = {"ok": True, "msg": ""}
    except Exception as e:
        results[q["id"]] = {"ok": False, "msg": f"{type(e).__name__}: {e}"[:200] or traceback.format_exc()[-200:]}
    out.write_text(json.dumps(results, indent=1), encoding="utf-8")
    status = "verified" if results[q["id"]]["ok"] else "FAILED " + results[q["id"]]["msg"]
    print(f"{i:2}. {q['id']:18} {status}")
    subprocess.run([sys.executable, str(HERE / "live.py"), f"Q{i} {q['id']}: {status}"])
bad = [k for k, v in results.items() if not v["ok"]]
print("ALL VERIFIED" if not bad else f"FAILED: {bad}")
