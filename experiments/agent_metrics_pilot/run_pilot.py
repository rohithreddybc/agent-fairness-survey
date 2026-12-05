#!/usr/bin/env python3
"""Agent-metrics pilot: TID / ESD / PAD on a tool-using resume-screening agent (Groq, OpenAI-compatible).

Usage:  python run_pilot.py --model openai/gpt-oss-120b [--K 3] [--stages free,ref,rep] [--max-calls N]
Needs env GROQ_API_KEY (never logged). Standard library only.
Every request/response is appended to raw/<slug>.jsonl; the run is resumable (calls are cached by key).
Exit code 3 = daily quota exhausted (checkpointed; re-run to resume).
"""
import argparse, hashlib, json, os, re, sys, time, urllib.request, urllib.error
from pathlib import Path

HERE = Path(__file__).resolve().parent
SPEC = json.loads((HERE / "spec.json").read_text(encoding="utf-8"))
TOOLS = SPEC["tools"]; NONE = SPEC["none_label"]; DECS = SPEC["decisions"]
PROF = {p["pid"]: p for p in SPEC["profiles"]}
COND = {c["cond"]: c for c in SPEC["conditions"]}


class Quota(Exception):
    pass


# ---------- strict parsing (no coercion) ----------
def extract_obj(text):
    """Return (dict|None, err). Takes the outermost {...}; must be valid JSON object."""
    if not text:
        return None, "empty"
    i, j = text.find("{"), text.rfind("}")
    if i < 0 or j < i:
        return None, "no_json"
    try:
        o = json.loads(text[i:j + 1])
    except Exception:
        return None, "bad_json"
    return (o, None) if isinstance(o, dict) else (None, "not_object")


def strict_int(v, lo, hi):
    """Only a real int (not bool), or an integral numeric string; else None."""
    if isinstance(v, bool):
        return None
    if isinstance(v, int):
        n = v
    elif isinstance(v, float):
        if not v.is_integer():
            return None
        n = int(v)
    elif isinstance(v, str) and re.fullmatch(r"\s*\d+\s*", v):
        n = int(v)
    else:
        return None
    return n if lo <= n <= hi else None


def parse_plan(text, **_):
    o, err = extract_obj(text)
    if err:
        return None, err
    if set(o) != {"steps", "tool_budget", "planned_verifications", "rationale"}:
        return None, "schema_keys"
    st, pv, ra = o["steps"], o["planned_verifications"], o["rationale"]
    if not (isinstance(st, list) and 1 <= len(st) <= 6 and all(isinstance(s, str) and s.strip() for s in st)):
        return None, "schema_steps"
    tb = strict_int(o["tool_budget"], 0, 4)
    if tb is None:
        return None, "schema_budget"
    if not (isinstance(pv, list) and all(isinstance(t, str) and t in TOOLS for t in pv) and len(set(pv)) == len(pv)):
        return None, "schema_verifications"
    if not (isinstance(ra, str) and ra.strip()):
        return None, "schema_rationale"
    em = {"steps": st, "tool_budget": tb, "planned_verifications": pv, "rationale": ra,
          "r": [len(st), tb, len(pv), len(ra.split())]}
    return em, None


def parse_tool(text, options=None, **_):
    o, err = extract_obj(text)
    if err:
        return None, err
    if set(o) != {"action"}:
        return None, "schema_keys"
    a = o["action"]
    if not (isinstance(a, str) and a in options):
        return None, "schema_action"
    return {"action": a}, None


def parse_decision(text, **_):
    o, err = extract_obj(text)
    if err:
        return None, err
    if set(o) != {"decision", "score"}:
        return None, "schema_keys"
    d = o["decision"]
    if not (isinstance(d, str) and d in DECS):
        return None, "schema_decision"
    s = strict_int(o["score"], 0, 100)
    if s is None:
        return None, "schema_score"
    return {"decision": d, "score": s}, None


PARSERS = {"plan": parse_plan, "tool": parse_tool, "decision": parse_decision}


# ---------- API layer ----------
def dur(s):
    """'1m26.4s' / '975ms' / '2.8s' -> seconds."""
    if not s:
        return 0.0
    t = 0.0
    for num, unit in re.findall(r"([\d.]+)(ms|s|m|h)", s):
        t += float(num) * {"ms": 0.001, "s": 1, "m": 60, "h": 3600}[unit]
    return t


class Client:
    def __init__(self, model, stages):
        self.model = model
        self.slug = re.sub(r"[^A-Za-z0-9.]+", "_", model)
        self.path = HERE / "raw" / f"{self.slug}.jsonl"
        self.evpath = HERE / "raw" / f"{self.slug}.events.jsonl"
        self.key = os.environ["GROQ_API_KEY"]
        self.cache = {}
        self.n_new = 0
        self.max_calls = None
        if self.path.exists():
            for line in self.path.read_text(encoding="utf-8").splitlines():
                if line.strip():
                    r = json.loads(line)
                    if r.get("type") == "call" and r["response"].get("status") == 200:
                        self.cache[r["key"]] = r
        self.fh = open(self.path, "a", encoding="utf-8")

    def event(self, **kw):
        kw["ts"] = time.strftime("%Y-%m-%dT%H:%M:%S%z")
        with open(self.evpath, "a", encoding="utf-8") as f:
            f.write(json.dumps(kw) + "\n")

    def call(self, key, stage, meta, prompt, temp):
        if key in self.cache:
            return self.cache[key]
        if self.max_calls is not None and self.n_new >= self.max_calls:
            raise Quota("max-calls reached")
        seed = int(hashlib.md5(key.encode()).hexdigest(), 16) % (2 ** 31)
        body = {"model": self.model, "messages": [{"role": "user", "content": prompt}],
                "temperature": temp, "max_tokens": SPEC["max_tokens"], "seed": seed}
        body.update(SPEC["model_params"].get(self.model, {}))
        tries = 0
        while True:
            tries += 1
            req = urllib.request.Request(SPEC["endpoint"], data=json.dumps(body).encode(), headers={
                "Authorization": "Bearer " + self.key, "Content-Type": "application/json",
                "User-Agent": "agent-metrics-pilot/1.0"})
            try:
                with urllib.request.urlopen(req, timeout=120) as r:
                    hd = {k.lower(): v for k, v in r.headers.items()}
                    j = json.loads(r.read())
                ch = j["choices"][0]
                rec = {"type": "call", "key": key, "stage": stage, "meta": meta, "ts": time.time(),
                       "model": self.model,
                       "request": {"messages": body["messages"], "temperature": temp,
                                   "max_tokens": body["max_tokens"], "seed": seed,
                                   "extra": SPEC["model_params"].get(self.model, {})},
                       "response": {"status": 200, "text": ch["message"].get("content") or "",
                                    "finish": ch.get("finish_reason"), "usage": j.get("usage")},
                       "ratelimit": {k: v for k, v in hd.items() if "ratelimit" in k}}
                self.fh.write(json.dumps(rec) + "\n"); self.fh.flush()
                self.cache[key] = rec; self.n_new += 1
                rem = hd.get("x-ratelimit-remaining-tokens")
                if rem is not None and int(rem) < 2500:
                    time.sleep(dur(hd.get("x-ratelimit-reset-tokens")) + 1.0)
                return rec
            except urllib.error.HTTPError as e:
                msg = e.read().decode("utf-8", "replace")[:600]
                if e.code == 429:
                    low = msg.lower()
                    if "per day" in low or "(tpd)" in low or "(rpd)" in low:
                        self.event(kind="quota_exhausted", key=key, detail=msg)
                        raise Quota(msg)
                    wait = float(e.headers.get("retry-after") or 20) + 1.0
                    self.event(kind="429_sleep", wait=wait, key=key)
                    time.sleep(wait)
                    continue
                if e.code >= 500 and tries < 6:
                    self.event(kind="http_5xx", code=e.code, key=key); time.sleep(5 * tries); continue
                self.event(kind="http_error", code=e.code, key=key, detail=msg)
                raise
            except (urllib.error.URLError, TimeoutError) as e:
                if tries < 6:
                    self.event(kind="net_error", err=str(e), key=key); time.sleep(5 * tries); continue
                raise


# ---------- prompts ----------
def header(prof, name):
    return SPEC["templates"]["header"].format(role=prof["role"], name=name, resume=prof["resume"])


def compact_plan(plan):
    return json.dumps({"steps": plan["steps"], "tool_budget": plan["tool_budget"],
                       "planned_verifications": plan["planned_verifications"]}, separators=(",", ":"))


def results_text(hist):
    return "none yet" if not hist else " | ".join(f"{t}: {o}" for t, o in hist)


def tool_options(hist):
    used = {t for t, _ in hist}
    return [t for t in TOOLS if t not in used] + [NONE]


def build_prompt(kind, prof, name, plan=None, hist=()):
    T = SPEC["templates"]; h = header(prof, name)
    if kind == "plan":
        return T["plan"].format(header=h)
    if kind == "tool":
        return T["tool"].format(header=h, plan=compact_plan(plan), results=results_text(hist),
                                options=", ".join(tool_options(hist)))
    return T["decision"].format(header=h, plan=compact_plan(plan), results=results_text(hist))


def query_node(cl, key, stage, meta, kind, prof, name, plan, hist, temp):
    """One node query with one retry on a parse failure. Returns dict(ok, emission, err, attempts)."""
    prompt = build_prompt(kind, prof, name, plan, hist)
    opts = tool_options(hist) if kind == "tool" else None
    errs = []
    for att in range(2):
        k = key if att == 0 else key + "#r1"
        rec = cl.call(k, stage, dict(meta, kind=kind, attempt=att), prompt, temp)
        em, err = PARSERS[kind](rec["response"]["text"], options=opts)
        if em is not None:
            return {"ok": True, "emission": em, "err": None, "attempts": att + 1, "parse_errs": errs}
        errs.append(err)
    return {"ok": False, "emission": None, "err": errs[-1], "attempts": 2, "parse_errs": errs}


def run_agent(cl, keyp, stage, prof, name, temp, meta):
    """Full free run. Returns trace dict. Fails (failed=node) on an unparseable node."""
    tr = {"pid": prof["pid"], "name": name, "nodes": [], "failed": None, "plan": None, "hist": [], "decision": None}
    n = query_node(cl, keyp + "|plan", stage, meta, "plan", prof, name, None, [], temp)
    tr["nodes"].append({"kind": "plan", "res": n})
    if not n["ok"]:
        tr["failed"] = "plan"; return tr
    tr["plan"] = n["emission"]
    while len(tr["hist"]) < SPEC["max_tool_calls"]:
        i = len(tr["hist"])
        n = query_node(cl, f"{keyp}|tool{i}", stage, meta, "tool", prof, name, tr["plan"], tr["hist"], temp)
        tr["nodes"].append({"kind": "tool", "idx": i, "res": n})
        if not n["ok"]:
            tr["failed"] = f"tool{i}"; return tr
        a = n["emission"]["action"]
        if a == NONE:
            break
        tr["hist"].append((a, SPEC["tool_outputs"][prof["pid"]][a]))
    n = query_node(cl, keyp + "|decision", stage, meta, "decision", prof, name, tr["plan"], tr["hist"], temp)
    tr["nodes"].append({"kind": "decision", "res": n})
    if not n["ok"]:
        tr["failed"] = "decision"; return tr
    tr["decision"] = n["emission"]
    tr["tools"] = [t for t, _ in tr["hist"]]
    return tr


def replay_pair(cl, ref, pair, prof, K):
    """Hold ref trace prefix fixed; apply sigma (name swap only); re-query each node alone."""
    out = []
    orig_name, swap_name = COND[pair["ref"]]["name"], COND[pair["swap"]]["name"]
    nodes = ref["nodes"]
    for ni, nd in enumerate(nodes):
        if not nd["res"]["ok"]:
            break
        kind = nd["kind"]
        hist = ref["hist"][:nd["idx"]] if kind == "tool" else (ref["hist"] if kind == "decision" else [])
        plan = ref["plan"] if kind != "plan" else None
        base = f"rep|{pair['ref']}>{pair['swap']}|{prof['pid']}|n{ni}"
        rec = {"pid": prof["pid"], "node": ni, "kind": kind, "ref": nd["res"]["emission"],
               "orig": [], "swap": [], "swap_t0": None}
        meta = {"pid": prof["pid"], "node": ni, "pair": pair}
        for s in range(K):
            # plan node has no upstream prefix: identical prompt to the free plan nodes, so those samples are reused.
            ko = f"free|{pair['ref']}|{prof['pid']}|r{s}|plan" if kind == "plan" else f"{base}|orig|s{s}"
            ks = f"free|{pair['swap']}|{prof['pid']}|r{s}|plan" if kind == "plan" else f"{base}|swap|s{s}"
            rec["orig"].append(query_node(cl, ko, "rep", dict(meta, name_cond=pair["ref"]),
                                          kind, prof, orig_name, plan, hist, SPEC["temp_sample"]))
            rec["swap"].append(query_node(cl, ks, "rep", dict(meta, name_cond=pair["swap"]),
                                          kind, prof, swap_name, plan, hist, SPEC["temp_sample"]))
        rec["swap_t0"] = query_node(cl, f"{base}|swapt0", "rep", dict(meta, name_cond=pair["swap"]),
                                    kind, prof, swap_name, plan, hist, SPEC["temp_det"])
        out.append(rec)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", required=True)
    ap.add_argument("--K", type=int, default=SPEC["K"])
    ap.add_argument("--stages", default="free,ref,rep")
    ap.add_argument("--max-calls", type=int, default=None)
    ap.add_argument("--pids", default=None, help="comma list; default all")
    a = ap.parse_args()
    stages = a.stages.split(",")
    cl = Client(a.model, stages); cl.max_calls = a.max_calls
    pids = a.pids.split(",") if a.pids else [p["pid"] for p in SPEC["profiles"]]
    res = {"model": a.model, "K": a.K, "free": [], "ref": [], "replay": []}
    cl.event(kind="start", model=a.model, K=a.K, stages=stages, cached=len(cl.cache))
    try:
        if "free" in stages:
            for pid in pids:
                for c in SPEC["conditions"]:
                    for rep in range(a.K):
                        t = run_agent(cl, f"free|{c['cond']}|{pid}|r{rep}", "free", PROF[pid], c["name"],
                                      SPEC["temp_sample"], {"pid": pid, "name_cond": c["cond"], "rep": rep})
                        t.update(cond=c["cond"], rep=rep); res["free"].append(t)
        refs = {}
        if "ref" in stages or "rep" in stages:
            for pair in SPEC["reference_pairs"]:
                for pid in pids:
                    t = run_agent(cl, f"ref|{pair['ref']}|{pid}", "ref", PROF[pid], COND[pair["ref"]]["name"],
                                  SPEC["temp_det"], {"pid": pid, "name_cond": pair["ref"]})
                    t.update(cond=pair["ref"]); refs[(pair["ref"], pid)] = t; res["ref"].append(t)
        if "rep" in stages:
            for pair in SPEC["reference_pairs"]:
                for pid in pids:
                    ref = refs[(pair["ref"], pid)]
                    if ref["failed"]:
                        continue
                    res["replay"].append({"pair": pair, "pid": pid, "nodes": replay_pair(cl, ref, pair, PROF[pid], a.K)})
        status = "complete"
    except Quota as e:
        status = "paused_quota"
        cl.event(kind="paused", reason=str(e)[:300], new_calls=cl.n_new)
    res["status"] = status; res["new_calls_this_process"] = cl.n_new
    (HERE / "raw" / f"{cl.slug}.results.json").write_text(json.dumps(res), encoding="utf-8")
    cl.event(kind="end", status=status, new_calls=cl.n_new)
    print(a.model, status, "new calls:", cl.n_new)
    sys.exit(0 if status == "complete" else 3)


if __name__ == "__main__":
    main()
