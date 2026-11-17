"""Inter-coder agreement (coder A = Claude Sonnet, coder B = GPT-6.1) and disagreement lists.
Usage: python -I agreement.py  -> agreement.json, disagreements_*.jsonl"""
import json, pathlib, collections

HERE = pathlib.Path(__file__).resolve().parent


def load(name):
    p = HERE / name
    return [json.loads(l) for l in open(p, encoding="utf-8") if l.strip()] if p.exists() else []


def kappa(a, b):
    n = len(a)
    if n == 0:
        return None
    po = sum(x == y for x, y in zip(a, b)) / n
    ca, cb = collections.Counter(a), collections.Counter(b)
    pe = sum(ca[k] * cb[k] for k in set(ca) | set(cb)) / n / n
    return None if pe == 1 else round((po - pe) / (1 - pe), 3), round(po, 3)


def compare(fileA, fileB, idf, fields, tag):
    A = sum((load(f) for f in fileA), []) if isinstance(fileA, list) else load(fileA)
    B = sum((load(f) for f in fileB), []) if isinstance(fileB, list) else load(fileB)
    if not A or not B:
        return None
    ka = {idf(r): r for r in A}
    kb = {idf(r): r for r in B}
    keys = [k for k in ka if k in kb]
    res = {"n_A": len(A), "n_B": len(B), "n_matched": len(keys), "fields": {}}
    dis = []
    for f, norm in fields:
        a = [norm(ka[k].get(f)) for k in keys]
        b = [norm(kb[k].get(f)) for k in keys]
        k, po = kappa(a, b)
        res["fields"][f] = {"kappa": k, "agreement": po, "n": len(keys),
                            "dist_A": collections.Counter(a).most_common(),
                            "dist_B": collections.Counter(b).most_common()}
    for k in keys:
        diffs = {f: [ka[k].get(f), kb[k].get(f)] for f, norm in fields if norm(ka[k].get(f)) != norm(kb[k].get(f))}
        if diffs:
            dis.append({"id": k, "diffs": diffs, "A": ka[k], "B": kb[k]})
    with open(HERE / f"disagreements_{tag}.jsonl", "w", encoding="utf-8") as fh:
        for d in dis:
            fh.write(json.dumps(d, ensure_ascii=False) + "\n")
    res["n_disagreeing_records"] = len(dis)
    return res


ident = lambda x: x
lst = lambda x: tuple(sorted(x or []))
incl = lambda v: "include" if v in ("INCLUDE_TOPICAL", "INCLUDE_PRIOR_ART") else ("borderline" if v == "BORDERLINE" else "exclude")
out = {
    "screen": compare("screen_A.jsonl", "screen_B.jsonl", lambda r: r["id"],
                      [("verdict", ident), ("primary_branch", ident), ("locus_tags", lst)], "screen"),
    "screen_binary": compare("screen_A.jsonl", "screen_B.jsonl", lambda r: r["id"],
                             [("verdict", incl)], "screen_binary"),
    "code_existing": compare("code_existing_A.jsonl", "code_existing_B.jsonl", lambda r: (r["key"], r["locus"]),
                             [("fairness_dimension", ident), ("operator", ident), ("evidence_type", ident),
                              ("demographic", ident)], "code_existing"),
    "code_new": compare("code_new_A.jsonl", "code_new_B.jsonl", lambda r: (r["key"], r["locus"]),
                        [("fairness_dimension", ident), ("operator", ident), ("evidence_type", ident),
                         ("demographic", ident)], "code_new"),
    "mitigation": compare("mitig_A.jsonl", "mitig_B.jsonl", lambda r: r["key"],
                          [("setting", ident), ("effect_direction", ident), ("utility_cost_reported", ident),
                           ("demographic", ident)], "mitigation"),
}
# Pooled statistics (rounds 1, 3, 8 and 11). Screening: the 229 distinct records screened blind by both
# coders (226 in rounds 1 and 3, 2 in round 8, 1 new record in round 11). The round-11 re-screen of
# round-1 record 2601.17492 is reported on its own (screen11) and not pooled twice.
SA = ["screen_A.jsonl", "screen2_A.jsonl", "screen4_A.jsonl"]
SB = ["screen_B.jsonl", "screen2_B.jsonl", "screen4_B.jsonl"]
out["screen_pooled_r1_r3_r8"] = compare(SA, SB, lambda r: r["id"], [("verdict", ident), ("locus_tags", lst)], "screen_pooled_r1_r3_r8")
new11 = [r for r in load("screen11_A.jsonl") if r["id"] != "2601.17492"]
with open(HERE / "_screen11_A_new.jsonl", "w", encoding="utf-8") as fh:
    for r in new11:
        fh.write(json.dumps(r) + chr(10))
with open(HERE / "_screen11_B_new.jsonl", "w", encoding="utf-8") as fh:
    for r in load("screen11_B.jsonl"):
        if r["id"] != "2601.17492":
            fh.write(json.dumps(r) + chr(10))
out["screen_pooled_r1_r3_r8_r11"] = compare(SA + ["_screen11_A_new.jsonl"], SB + ["_screen11_B_new.jsonl"], lambda r: r["id"],
                                            [("verdict", ident), ("locus_tags", lst)], "screen_pooled_r1_r3_r8_r11")
(HERE / "_screen11_A_new.jsonl").unlink()
(HERE / "_screen11_B_new.jsonl").unlink()
out["screen_pooled_r1_r3_r8_r11_r13"] = None  # filled below (round 13 adds 2604.15078)
out["screen11"] = compare("screen11_A.jsonl", "screen11_B.jsonl", lambda r: r["id"],
                          [("verdict", ident), ("primary_branch", ident), ("locus_tags", lst)], "screen11")
CF = [("fairness_dimension", ident), ("operator", ident), ("evidence_type", ident), ("demographic", ident)]
out["code_new_pooled_r1_r3_r8"] = compare(["code_new_A.jsonl", "code_new2_A.jsonl", "code_new4_A.jsonl"],
                                          ["code_new_B.jsonl", "code_new2_B.jsonl", "code_new4_B.jsonl"],
                                          lambda r: (r["key"], r["locus"]), CF, "code_new_pooled_r1_r3_r8")
out["code_new_pooled_r1_r3_r8_r11"] = compare(["code_new_A.jsonl", "code_new2_A.jsonl", "code_new4_A.jsonl", "code_new11_A.jsonl"],
                                              ["code_new_B.jsonl", "code_new2_B.jsonl", "code_new4_B.jsonl", "code_new11_B.jsonl"],
                                              lambda r: (r["key"], r["locus"]), CF, "code_new_pooled_r1_r3_r8_r11")
out["code_new11"] = compare("code_new11_A.jsonl", "code_new11_B.jsonl", lambda r: (r["key"], r["locus"]), CF, "code_new11")
# Round 13 (2026-11-13): one new record screened blind by both coders (2604.15078). Pooled over 230 records.
for f, src in (("_screen11_A_new.jsonl", "screen11_A.jsonl"), ("_screen11_B_new.jsonl", "screen11_B.jsonl")):
    with open(HERE / f, "w", encoding="utf-8") as fh:
        for r in load(src):
            if r["id"] != "2601.17492":
                fh.write(json.dumps(r) + chr(10))
out["screen_pooled_r1_r3_r8_r11_r13"] = compare(SA + ["_screen11_A_new.jsonl", "screen13_A.jsonl"],
                                                SB + ["_screen11_B_new.jsonl", "screen13_B.jsonl"], lambda r: r["id"],
                                                [("verdict", ident), ("locus_tags", lst)], "screen_pooled_r1_r3_r8_r11_r13")
(HERE / "_screen11_A_new.jsonl").unlink()
(HERE / "_screen11_B_new.jsonl").unlink()
out["screen13"] = compare("screen13_A.jsonl", "screen13_B.jsonl", lambda r: r["id"],
                          [("verdict", ident), ("primary_branch", ident), ("locus_tags", lst)], "screen13")
# All 108 dual-coded entries (68 original + 40 extension), the blind abstract-level coding before adjudication.
out["code_all_pooled_108"] = compare(["code_existing_A.jsonl", "code_new_A.jsonl", "code_new2_A.jsonl", "code_new4_A.jsonl", "code_new11_A.jsonl"],
                                     ["code_existing_B.jsonl", "code_new_B.jsonl", "code_new2_B.jsonl", "code_new4_B.jsonl", "code_new11_B.jsonl"],
                                     lambda r: (r["key"], r["locus"]), CF, "code_all_pooled_108")
out["note"] = ("Coder A is Claude Sonnet except round 8 (Claude Opus, the adjudicator's model; see ADJUDICATION_LOG.md Round 8). "
               "Round 11 and 13 coder A: Claude Sonnet subagent; coder B: GPT-6.1 (codex exec, reasoning effort high). "
               "The coding kappas describe the blind abstract-level coding before adjudication and before the single-pass "
               "checks (strict rule, operator validation, full-text verification, H8); they are not agreement on the final labels.")
json.dump(out, open(HERE / "agreement.json", "w", encoding="utf-8"), indent=1, default=str)
for t, r in out.items():
    if isinstance(r, dict) and "fields" in r:
        print(t, "matched", r["n_matched"], "disagreeing", r["n_disagreeing_records"],
              {f: (v["kappa"], v["agreement"]) for f, v in r["fields"].items()})
