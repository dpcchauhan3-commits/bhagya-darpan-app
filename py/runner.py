"""Runs the unchanged report scripts inside Pyodide (the phone browser).

make(client_json, kind, lang, questions_json) -> HTML string of the finished report.
qa_build.py measures card heights with headless Chrome; here that call is answered by the
browser itself through js.measureCards (same formula, same fonts).
"""
import sys, os, json, runpy, re, io, contextlib, subprocess, types

ENGINE = "/tmp/bd"
if ENGINE not in sys.path:
    sys.path.insert(0, ENGINE)


def _fake_run(cmd, **kw):
    """Stand-in for subprocess.run([...chrome..., '--dump-dom', 'file://x.html'])."""
    import js
    path = cmd[-1].replace("file://", "")
    html = open(path, encoding="utf-8").read()
    css = re.search(r"<style>(.*?)</style>", html, re.S).group(1)
    body_cls = re.search(r'<body class="([^"]*)"', html).group(1)
    inner = re.search(r'(<div id="w".*)<script>', html, re.S).group(1)
    hs = js.measureCards(css, body_cls, inner)
    return types.SimpleNamespace(stdout=f'<body data-h="{hs}"></body>', stderr="", returncode=0)


subprocess.run = _fake_run


def make(client_json, kind, lang, questions_json="[]", today=None):
    os.makedirs(ENGINE + "/out", exist_ok=True)
    cl = json.loads(client_json)
    cl["slug"] = "client"
    cj = ENGINE + "/out/client.json"
    json.dump(cl, open(cj, "w"), ensure_ascii=False)
    for m in [m for m in sys.modules if m == "engine" or m.startswith("engine.")]:
        sys.modules.pop(m)          # fresh engine state for every report
    out = io.StringIO()
    try:
        if kind == "bd":
            sys.argv = ["build_client.py", cj, lang]
            with contextlib.redirect_stdout(out):
                runpy.run_path(ENGINE + "/build_client.py", run_name="__main__")
            path = f"{ENGINE}/out/client_{lang}.html"
        else:
            qf = ENGINE + "/out/questions.json"
            json.dump({"client": cj, "date": today or cl.get("report_date"), "years": 3,
                       "questions": json.loads(questions_json)}, open(qf, "w"), ensure_ascii=False)
            sys.argv = ["qa_build.py", qf, lang]
            with contextlib.redirect_stdout(out):
                runpy.run_path(ENGINE + "/qa_build.py", run_name="__main__")
            path = f"{ENGINE}/out/QA_client_{lang}.html"
        html = open(path, encoding="utf-8").read()
    finally:
        for f in os.listdir(ENGINE + "/out"):   # leave no client data behind
            os.unlink(os.path.join(ENGINE, "out", f))
    return html


def summary(client_json, lang, fees_json="{}"):
    """Free 3-page summary + Ankmitra facts. Returns JSON {"html": ..., "facts": {...}}."""
    os.makedirs(ENGINE + "/out", exist_ok=True)
    cl = json.loads(client_json)
    cl["slug"] = "client"
    cj = ENGINE + "/out/client.json"
    json.dump(cl, open(cj, "w"), ensure_ascii=False)
    ff = ENGINE + "/out/fees.json"
    json.dump(json.loads(fees_json or "{}"), open(ff, "w"))
    for m in [m for m in sys.modules if m == "engine" or m.startswith("engine.")]:
        sys.modules.pop(m)
    out = io.StringIO()
    try:
        sys.argv = ["summary_build.py", cj, lang, ff]
        with contextlib.redirect_stdout(out):
            runpy.run_path(ENGINE + "/summary_build.py", run_name="__main__")
        html = open(f"{ENGINE}/out/SUM_client_{lang}.html", encoding="utf-8").read()
        facts = json.load(open(f"{ENGINE}/out/BOT_client_{lang}.json", encoding="utf-8"))
    finally:
        for f in os.listdir(ENGINE + "/out"):
            os.unlink(os.path.join(ENGINE, "out", f))
    return json.dumps({"html": html, "facts": facts}, ensure_ascii=False)
