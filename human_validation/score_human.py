#!/usr/bin/env python
"""Score the human labeling exercise. Standard library + openpyxl only.

Setup (once, in a local venv, never global pip):
    uv venv .venv
    uv pip install --python .venv/Scripts/python.exe openpyxl      (Windows; .venv/bin/python elsewhere)

Stage 1  (after both coders have saved their sheets):
    python score_human.py
  - validates both coders' T1_entries.xlsx and T2_screening.xlsx (allowed values, blanks, item ids)
  - Cohen's kappa (bootstrap 95% CI, 2000 resamples, seed 20261115) and percent agreement for
    coder1-vs-coder2, coder1-vs-model, coder2-vs-model, with confusion matrices
  - writes results/agreement_report.md, results/agreement.json and results/adjudication.xlsx
    (human-human disagreements only; no model labels)

Stage 2  (after the adjudication meeting, adjudication.xlsx filled in):
    python score_human.py --final
  - human-final labels = agreements + adjudicated values
  - recomputes the Fig. 8 / Fig. 9 grids exactly as data_release/extension/figure_counts.py does,
    from human-final labels, compares cell by cell with figure_counts.json
  - writes results/REPORT.md and results/figure_counts_human.json

Options: --coder1 DIR --coder2 DIR --key FILE --out DIR --figure-counts FILE
         --allow-incomplete (score what is filled; blanks are reported and skipped)
         (Round 13: --exclude-fulltext is removed. No item is dropped; T1 agreement is reported on all items and,
          separately, on two evidence strata: items decided from the abstract by both coders and the model, and
          items where any of them used the full text.)
         --force-adjudication (overwrite a filled adjudication.xlsx; never needed normally)
Round 2 (full-text re-labelling of the T1 full-text stratum; sheets T1_fulltext.xlsx, sheet T1_fulltext):
    python score_human.py --fulltext
  - validates both full-text sheets against the stratum (key fulltext_checked, or used_fulltext = yes in round 1),
    computes coder1-vs-coder2 and coder-vs-model agreement from the full-text labels, and writes
    results/agreement_fulltext_report.md, results/agreement_fulltext.json, results/adjudication_fulltext.xlsx
    (human-human disagreements only; no model labels; fulltext_url included)
    python score_human.py --fulltext --final --adjudication A.xlsx --ft-adjudication B.xlsx
  - human-final T1 labels: abstract-stratum items = round-1 agreements + round-1 adjudication; full-text-stratum items =
    round-2 full-text agreements + round-2 adjudication. T2 is unchanged (round 1). Writes REPORT_fulltext.md,
    figure_counts_human_fulltext.json and human_final_labels_fulltext.json (with the source of each T1 label).
  Options: --ft-coder1 DIR --ft-coder2 DIR (default packet_round2/B_fulltext/coderN, the returned folders)
           --adjudication FILE (round-1 adjudication, default OUT/adjudication.xlsx)  --ft-adjudication FILE
Without --fulltext nothing changes from rounds 11-13.
The answer key is read only by this script, and only to compare. Do not open it during labeling or adjudication.
"""
import argparse, json, math, pathlib, random, sys, collections
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.utils import get_column_letter

HERE = pathlib.Path(__file__).resolve().parent
SEED, NBOOT = 20261115, 2000

LOCI = ["C1", "C2", "C3", "C4", "C5", "T"]
DIMS = ["group", "individual", "counterfactual", "unspecified"]
OPS = ["ATTENUATE", "PRESERVE", "AMPLIFY", "GENERATE", "UNCHARACTERIZED"]
BASES = ["natural", "intervention", "condition_contrast"]
ALLOWED = {
    "T1": {"used_fulltext": ["yes", "no"], "locus_supported": ["yes", "no"], "grid_eligible": ["yes", "no"], "fairness_dimension": DIMS,
           "operator": OPS, "operator_basis": BASES, "confidence": ["high", "medium", "low"]},
    "T2": {"verdict": ["topical", "prior-art", "precursor", "borderline", "exclude"],
           "primary_locus": LOCI + ["none"], "confidence": ["high", "medium", "low"]},
}
SCORED = {"T1": ["locus_supported", "grid_eligible", "fairness_dimension", "operator"],
          "T2": ["verdict", "primary_locus"]}
FILES = {"T1": ("T1_entries.xlsx", "T1_entries"), "T2": ("T2_screening.xlsx", "T2_screening"),
         "T1F": ("T1_fulltext.xlsx", "T1_fulltext")}  # T1F: round-2 full-text sheet, same columns and values as T1
ALLOWED["T1F"] = ALLOWED["T1"]
SCORED["T1F"] = SCORED["T1"]
T1_FIELDS = ("locus_supported", "grid_eligible", "fairness_dimension", "operator", "operator_basis")


def norm(task, field, v):
    if v is None:
        return None
    s = str(v).strip()
    if s == "":
        return None
    if field == "operator":
        return s.upper()
    s = s.lower()
    if field == "verdict":
        s = s.replace("_", "-").replace(" ", "-")
    if field == "primary_locus" and s != "none":
        s = s.upper()
    return s


def load_sheet(path, sheet):
    wb = load_workbook(path, data_only=True)
    if sheet not in wb.sheetnames:
        raise SystemExit(f"{path}: sheet '{sheet}' not found (found {wb.sheetnames}). Do not rename sheets.")
    ws = wb[sheet]
    rows = list(ws.iter_rows(values_only=True))
    hdr = [str(h).strip() if h is not None else "" for h in rows[0]]
    out = collections.OrderedDict()
    dup = []
    for r in rows[1:]:
        rec = dict(zip(hdr, r))
        iid = rec.get("item_id")
        if iid is None or str(iid).strip() == "":
            continue
        iid = str(iid).strip()
        if iid in out:
            dup.append(iid)
        out[iid] = rec
    return hdr, out, dup


def load_coder(task, folder):
    fn, sheet = FILES[task]
    p = pathlib.Path(folder) / fn
    if not p.exists():
        raise SystemExit(f"Missing file: {p}")
    hdr, recs, dup = load_sheet(p, sheet)
    need = ["item_id"] + list(ALLOWED[task]) + ["notes"]
    miss = [c for c in need if c not in hdr]
    if miss:
        raise SystemExit(f"{p}: missing columns {miss}. Do not rename or delete columns.")
    lab, probs = {}, []
    for iid, rec in recs.items():
        d = {}
        for f, allowed in ALLOWED[task].items():
            v = norm(task, f, rec.get(f))
            if v is not None and v not in allowed:
                probs.append((iid, f, "invalid", rec.get(f)))
                v = None
            elif v is None and f == "operator_basis":
                if norm(task, "operator", rec.get("operator")) not in (None, "UNCHARACTERIZED"):
                    probs.append((iid, f, "blank", None))  # required when operator is substantive
            elif v is None and f != "confidence":
                probs.append((iid, f, "blank", None))
            elif v is None:
                probs.append((iid, f, "blank-confidence", None))
            d[f] = v
        d["notes"] = (rec.get("notes") or "").strip() if isinstance(rec.get("notes"), str) else (str(rec.get("notes")) if rec.get("notes") is not None else "")
        d["_title"] = rec.get("title")
        d["_abstract"] = rec.get("abstract")
        d["_locus_under_review"] = rec.get("locus_under_review")
        d["_fulltext_url"] = rec.get("fulltext_url")
        lab[iid] = d
    if dup:
        probs.append((",".join(dup), "item_id", "duplicate", None))
    return lab, probs, p


def kappa(a, b, labels):
    n = len(a)
    if n == 0:
        return float("nan")
    po = sum(x == y for x, y in zip(a, b)) / n
    ca, cb = collections.Counter(a), collections.Counter(b)
    pe = sum(ca[l] * cb[l] for l in labels) / (n * n)
    if pe >= 1.0:
        return 1.0 if po == 1.0 else float("nan")
    return (po - pe) / (1 - pe)


def boot_ci(a, b, labels, seed=SEED, nboot=NBOOT):
    rng = random.Random(seed)
    n = len(a)
    ks = []
    for _ in range(nboot):
        idx = [rng.randrange(n) for _ in range(n)]
        k = kappa([a[i] for i in idx], [b[i] for i in idx], labels)
        if not math.isnan(k):
            ks.append(k)
    if len(ks) < nboot * 0.5:
        return (float("nan"), float("nan"), len(ks))
    ks.sort()
    return (ks[int(0.025 * len(ks))], ks[min(len(ks) - 1, int(0.975 * len(ks)))], len(ks))


def stats(a, b, labels):
    n = len(a)
    if n == 0:
        return {"n": 0, "pct_agreement": None, "kappa": None, "ci_lo": None, "ci_hi": None}
    k = kappa(a, b, labels)
    lo, hi, nv = boot_ci(a, b, labels)
    f = lambda x: None if (x is None or (isinstance(x, float) and math.isnan(x))) else round(x, 4)
    return {"n": n, "pct_agreement": round(100 * sum(x == y for x, y in zip(a, b)) / n, 2), "kappa": f(k),
            "ci_lo": f(lo), "ci_hi": f(hi), "valid_resamples": nv,
            "note": "kappa undefined (no variation in at least one rater and agreement < 100%)" if f(k) is None else ""}


def confusion(a, b, labels):
    m = {x: {y: 0 for y in labels} for x in labels}
    for x, y in zip(a, b):
        m[x][y] += 1
    return m


def cm_md(m, labels, rname, cname):
    h = f"| {rname} \\ {cname} | " + " | ".join(labels) + " |\n|" + "---|" * (len(labels) + 1) + "\n"
    for x in labels:
        h += f"| {x} | " + " | ".join(str(m[x][y]) for y in labels) + " |\n"
    return h


def fmt(s):
    if s["n"] == 0:
        return "n=0"
    k = "n/a" if s["kappa"] is None else f"{s['kappa']:.3f}"
    ci = "n/a" if s["ci_lo"] is None else f"[{s['ci_lo']:.3f}, {s['ci_hi']:.3f}]"
    return f"n={s['n']}, agree {s['pct_agreement']:.1f}%, kappa {k} {ci}"


def pair_table(task, A, B, keyrows, names, skip=set()):
    """Returns per-field per-pair stats and confusion matrices."""
    res = {}
    for f in SCORED[task]:
        labels = ALLOWED[task][f]
        res[f] = {}
        for (na, la), (nb, lb) in [((names[0], A), (names[1], B)), ((names[0], A), ("model", keyrows)),
                                   ((names[1], B), ("model", keyrows))]:
            ids = [i for i in la if i in lb and i not in skip and la[i][f] is not None and lb[i].get(f) is not None]
            a = [la[i][f] for i in ids]
            b = [lb[i][f] for i in ids]
            res[f][f"{na} vs {nb}"] = {"stats": stats(a, b, labels), "confusion": confusion(a, b, labels), "labels": labels,
                                       "rows": na, "cols": nb}
    return res


def make_md_pairs(res, task):
    md = ""
    for f, d in res.items():
        md += f"\n#### {task} / {f}\n\n| pair | n | % agreement | kappa | 95% CI (bootstrap) |\n|---|---|---|---|---|\n"
        for pn, v in d.items():
            s = v["stats"]
            if s["n"] == 0:
                md += f"| {pn} | 0 | | | |\n"
                continue
            k = "n/a" if s["kappa"] is None else f"{s['kappa']:.3f}"
            ci = "n/a" if s["ci_lo"] is None else f"[{s['ci_lo']:.3f}, {s['ci_hi']:.3f}]"
            md += f"| {pn} | {s['n']} | {s['pct_agreement']:.1f} | {k} | {ci} |\n"
        for pn, v in d.items():
            if v["stats"]["n"]:
                md += f"\nConfusion, {pn} (rows = {v['rows']}, columns = {v['cols']}):\n\n" + cm_md(v["confusion"], v["labels"], v["rows"], v["cols"])
    return md


def write_adjudication(path, rows, force, with_url=False, instructions=None):
    if path.exists() and not force:
        try:
            ws = load_workbook(path)["adjudication"]
            hdr = [c.value for c in ws[1]]
            j = hdr.index("final_value")
            if any(r[j] not in (None, "") for r in ws.iter_rows(min_row=2, values_only=True)):
                print(f"NOTE: {path} already has adjudicated values; not overwritten (use --force-adjudication).")
                return False
        except Exception:
            pass
    wb = Workbook()
    ws = wb.active
    ws.title = "adjudication"
    cols = ["item_id", "task", "field", "title", "locus_under_review", "abstract"] + (["fulltext_url"] if with_url else []) \
        + ["coder1", "coder2", "final_value", "rationale"]
    ws.append(cols)
    fv = get_column_letter(cols.index("final_value") + 1)
    widths = {"fulltext_url": 28, "item_id": 8, "task": 6, "field": 18, "title": 32, "locus_under_review": 24, "abstract": 80, "coder1": 16,
              "coder2": 16, "final_value": 18, "rationale": 50}
    for j, c in enumerate(cols, 1):
        ws.cell(1, j).font = Font(bold=True)
        ws.cell(1, j).fill = PatternFill("solid", fgColor="FFF2CC" if c in ("final_value", "rationale") else "D9E2F3")
        ws.column_dimensions[get_column_letter(j)].width = widths[c]
    dvs = {}
    for ri, r in enumerate(rows, 2):
        ws.append([r.get(c) if c != "final_value" and c != "rationale" else None for c in cols])
        ws.row_dimensions[ri].height = min(400, max(45, 15 * (int(len(str(r["abstract"] or "")) / 85) + 2)))
        for j in range(1, len(cols) + 1):
            ws.cell(ri, j).alignment = Alignment(wrap_text=True, vertical="top")
        dvs.setdefault((r["task"], r["field"]), []).append(f"{fv}{ri}")
    for (t, f), cells in dvs.items():
        dv = DataValidation(type="list", formula1='"' + ",".join(ALLOWED[t][f]) + '"', allow_blank=True,
                            showErrorMessage=True, errorStyle="stop", error="Pick a value from the list.")
        ws.add_data_validation(dv)
        for c in cells:
            dv.add(c)
    ws.freeze_panes = "D2"
    if instructions:
        wi = wb.create_sheet("instructions", 0)
        for line in instructions:
            wi.append([line])
        wi.column_dimensions["A"].width = 120
        for row in wi.iter_rows():
            row[0].alignment = Alignment(wrap_text=True, vertical="top")
        wi["A1"].font = Font(bold=True, size=13)
        wb.active = 1
    wb.save(path)
    return True


def read_adjudication(path):
    if not path.exists():
        raise SystemExit(f"{path} not found. Run stage 1 first.")
    ws = load_workbook(path, data_only=True)["adjudication"]
    rows = list(ws.iter_rows(values_only=True))
    hdr = list(rows[0])
    out = {}
    for r in rows[1:]:
        d = dict(zip(hdr, r))
        if d.get("item_id") is None:
            continue
        v = d.get("final_value")
        out[(str(d["item_id"]), d["task"], d["field"])] = (norm(d["task"], d["field"], v), d.get("rationale"),
                                                          d.get("coder1"), d.get("coder2"))
    return out


# ----------------------------------------------------------------- grids (as figure_counts.py)
def grid(entries, field, cols):
    g = {l: {c: 0 for c in cols} for l in LOCI}
    for e in entries:
        g[e["locus"]][e[field]] += 1
    return g


def obb(es):
    """Counts of entries by operator x evidence basis (human-only field; 'none' where operator is UNCHARACTERIZED)."""
    g = {o: {b: 0 for b in BASES + ["none"]} for o in OPS}
    for e in es:
        g[e["operator"]][e.get("operator_basis") or "none"] += 1
    return g


def build_grids(ents):
    out = {}
    elig = lambda es: [e for e in es if e["grid_eligible"] == "yes"]
    orig = [e for e in ents if e["cohort"] == "original"]
    for name, es in (("unfiltered_original_corpus", orig), ("unfiltered_extended_corpus", ents),
                     ("original_corpus", elig(orig)), ("extended_corpus", elig(ents))):
        out[name] = {"papers": len({e["paper_key"] for e in es}), "entries": len(es),
                     "dimension_grid": grid(es, "fairness_dimension", DIMS), "operator_grid": grid(es, "operator", OPS),
                     "operator_by_basis": obb(es)}
    return out


def compare_grids(h, m):
    diffs, cells = [], 0
    for sec in h:
        for k in ("papers", "entries"):
            cells += 1
            if h[sec][k] != m[sec][k]:
                diffs.append((sec, k, "-", m[sec][k], h[sec][k]))
        for gname, cols in (("dimension_grid", DIMS), ("operator_grid", OPS)):
            for l in LOCI:
                for c in cols:
                    cells += 1
                    mv, hv = m[sec][gname][l][c], h[sec][gname][l][c]
                    if mv != hv:
                        diffs.append((sec, gname, f"{l}/{c}", mv, hv))
    return diffs, cells


def grid_md(g, cols, title):
    s = f"{title}\n\n| locus | " + " | ".join(cols) + " | total |\n|" + "---|" * (len(cols) + 2) + "\n"
    for l in LOCI:
        s += f"| {l} | " + " | ".join(str(g[l][c]) for c in cols) + f" | {sum(g[l].values())} |\n"
    s += "| total | " + " | ".join(str(sum(g[l][c] for l in LOCI)) for c in cols) + f" | {sum(sum(r.values()) for r in g.values())} |\n"
    return s


def ft_stratum(kt1, c1, c2):
    """T1 full-text stratum: model checked the full text (key), or any coder marked used_fulltext = yes in round 1."""
    return {i for i in kt1 if kt1[i].get("model_extra", {}).get("fulltext_checked")
            or any(c.get(i, {}).get("used_fulltext") == "yes" for c in (c1, c2))}


def resolve_t1(A, B, adj, i, problems):
    """Agreement or adjudicated value for each T1 field of item i (same rules as stage 2)."""
    d = {}
    for f in T1_FIELDS:
        x, y = A[i][f], B[i][f]
        if f == "operator_basis" and d.get("operator") == "UNCHARACTERIZED":
            d[f] = None
            continue
        if x is not None and x == y:
            d[f] = x
        else:
            ent = adj.get((i, "T1", f))
            if ent is None or ent[0] is None:
                problems.append((i, "T1", f, x, y))
                d[f] = None
            else:
                if ent[0] not in ALLOWED["T1"][f]:
                    problems.append((i, "T1", f, "invalid final", ent[0]))
                d[f] = ent[0]
    return d


def load_ft_coders(a, ids):
    """Load and validate the round-2 sheets; returns {coder: labels}, bad flag, validation markdown."""
    res, bad, md = {}, False, "## Validation (full-text round)\n\n"
    for cn, folder in (("coder1", a.ft_coder1), ("coder2", a.ft_coder2)):
        lab, probs, p = load_coder("T1F", folder)
        res[cn] = lab
        missing, extra = sorted(ids - set(lab)), sorted(set(lab) - ids)
        blanks = [x for x in probs if x[2] == "blank"]
        inval = [x for x in probs if x[2] in ("invalid", "duplicate")]
        cb = [x for x in probs if x[2] == "blank-confidence"]
        not_ft = sorted(i for i, d in lab.items() if d.get("used_fulltext") == "no")
        md += (f"- {cn}: {len(lab)} rows; blanks {len(blanks)}; blank confidence {len(cb)}; invalid or duplicate {len(inval)}; "
               f"missing ids {len(missing)}; unknown ids {len(extra)}; used_fulltext = no on {len(not_ft)} rows\n")
        if blanks or inval or missing or extra:
            bad = True
            print(f"[{cn} T1 full text] PROBLEMS in {p}:")
            for x in (blanks + inval)[:60]:
                print("   ", x)
            if missing or extra:
                print("    missing ids:", missing[:10], " unknown ids:", extra[:10])
    return res, bad, md


def stage_fulltext(a, kt, mdl):
    """Round 2, stage 1: agreement on the full-text stratum from full-text labels + adjudication_fulltext.xlsx."""
    out = pathlib.Path(a.out)
    c1 = c2 = {}
    try:
        c1, c2 = load_coder("T1", a.coder1)[0], load_coder("T1", a.coder2)[0]
    except SystemExit:
        print("NOTE: round-1 sheets not readable; stratum derived from key fulltext_checked only.")
    ids = ft_stratum(kt["T1"], c1, c2)
    ft, bad, vmd = load_ft_coders(a, ids)
    if bad and not a.allow_incomplete:
        raise SystemExit("\nFix the problems above (or pass --allow-incomplete to score what is filled).")
    A, B = ft["coder1"], ft["coder2"]
    res = pair_table("T1", A, B, mdl["T1"], ("coder1", "coder2"), set(kt["T1"]) - ids)
    ii = [i for i in A if i in B and A[i]["operator_basis"] and B[i]["operator_basis"]]
    xa, xb = [A[i]["operator_basis"] for i in ii], [B[i]["operator_basis"] for i in ii]
    res["operator_basis"] = {"coder1 vs coder2": {"stats": stats(xa, xb, BASES), "confusion": confusion(xa, xb, BASES),
                                                  "labels": BASES, "rows": "coder1", "cols": "coder2"}}
    md = (f"# Agreement report, full-text round\n\nSeed {SEED}, {NBOOT} bootstrap resamples. T1 full-text stratum, {len(ids)} items, "
          f"labelled from the full text. Model labels are the final labels behind the figures.\n\n" + vmd + make_md_pairs(res, "T1"))
    for cn in ("coder1", "coder2"):
        md += f"\n{cn} confidence distribution: {dict(collections.Counter(d['confidence'] for d in ft[cn].values()))}\n"
    (out / "agreement_fulltext_report.md").write_text(md, encoding="utf-8")
    json.dump(res, open(out / "agreement_fulltext.json", "w", encoding="utf-8"), indent=1)
    for f, d in res.items():
        print(f"T1-fulltext/{f}")
        for pn, v in d.items():
            print(f"   {pn:20s} {fmt(v['stats'])}")
    rows = []
    for i in sorted(ids):
        if i not in A or i not in B:
            continue
        for f in T1_FIELDS:
            x, y = A[i][f], B[i][f]
            if f == "operator_basis":
                if not (x != y and not (A[i]["operator"] == "UNCHARACTERIZED" and B[i]["operator"] == "UNCHARACTERIZED")):
                    continue
            elif not (x is not None and y is not None and x != y):
                continue
            rows.append({"item_id": i, "task": "T1", "field": f, "title": A[i]["_title"], "locus_under_review": A[i]["_locus_under_review"],
                         "abstract": A[i]["_abstract"], "fulltext_url": A[i]["_fulltext_url"], "coder1": x or "(blank)", "coder2": y or "(blank)"})
    instr = ["Round 2, adjudication of the full-text labels (B disagreements)",
             "Both annotators meet. For each row decide the final value together, from the full text (fulltext_url) and the guide's rules.",
             "Do not consult model labels, key/, the survey or any AI tool. Do not re-open items that are not listed.",
             "Type the value in final_value (dropdown); no blank may remain. Write a one-line rationale. If you cannot agree, apply the guide's default and write 'default'."]
    wrote = write_adjudication(out / "adjudication_fulltext.xlsx", rows, a.force_adjudication, with_url=True, instructions=instr)
    print(f"\nFull-text disagreements to adjudicate: {len(rows)}" + (f" -> {out / 'adjudication_fulltext.xlsx'}" if wrote else ""))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--coder1", default=str(HERE / "coder1"))
    ap.add_argument("--coder2", default=str(HERE / "coder2"))
    ap.add_argument("--key", default=str(HERE / "key" / "ANSWER_KEY_DO_NOT_SHARE.json"))
    ap.add_argument("--out", default=str(HERE / "results"))
    ap.add_argument("--figure-counts", default=str(HERE.parent / "data_release" / "extension" / "figure_counts.json"))
    ap.add_argument("--final", action="store_true")
    ap.add_argument("--fulltext", action="store_true", help="round 2: score the full-text sheets (T1_fulltext.xlsx)")
    ap.add_argument("--ft-coder1", default=str(HERE / "packet_round2" / "B_fulltext" / "coder1"))
    ap.add_argument("--ft-coder2", default=str(HERE / "packet_round2" / "B_fulltext" / "coder2"))
    ap.add_argument("--adjudication", default=None, help="round-1 adjudication file for --final (default OUT/adjudication.xlsx)")
    ap.add_argument("--ft-adjudication", default=None, help="round-2 adjudication file for --fulltext --final (default OUT/adjudication_fulltext.xlsx)")
    ap.add_argument("--allow-incomplete", action="store_true")
    ap.add_argument("--force-adjudication", action="store_true")
    a = ap.parse_args()
    out = pathlib.Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    key = json.load(open(a.key, encoding="utf-8"))
    kt = {"T1": {r["item_id"]: r for r in key["T1"]}, "T2": {r["item_id"]: r for r in key["T2"]}}
    mdl = {t: {i: dict(r["model"]) for i, r in kt[t].items()} for t in kt}
    for i, m in mdl["T2"].items():  # derived binary field for T2
        m["admitted"] = None

    if a.fulltext and not a.final:
        return stage_fulltext(a, kt, mdl)
    coders, bad = {}, False
    report_val = "## Validation\n\n"
    for t in ("T1", "T2"):
        for cn, folder in (("coder1", a.coder1), ("coder2", a.coder2)):
            lab, probs, p = load_coder(t, folder)
            coders[(t, cn)] = lab
            missing = sorted(set(kt[t]) - set(lab))
            extra = sorted(set(lab) - set(kt[t]))
            blanks = [x for x in probs if x[2] == "blank"]
            inval = [x for x in probs if x[2] in ("invalid", "duplicate")]
            cb = [x for x in probs if x[2] == "blank-confidence"]
            report_val += (f"- {cn} {t}: {len(lab)} rows; blanks in scored/required fields {len(blanks)}; blank confidence {len(cb)}; "
                           f"invalid or duplicate {len(inval)}; missing ids {len(missing)}; unknown ids {len(extra)}\n")
            if blanks or inval or missing or extra:
                bad = True
                print(f"[{cn} {t}] PROBLEMS in {p}:")
                for x in (blanks + inval)[:60]:
                    print("   ", x)
                if len(blanks + inval) > 60:
                    print(f"    ... {len(blanks + inval) - 60} more")
                if missing or extra:
                    print("    missing ids:", missing[:10], " unknown ids:", extra[:10])
    if bad and not a.allow_incomplete:
        raise SystemExit("\nFix the problems above (or pass --allow-incomplete to score what is filled).")

    skip = {"T1": set(), "T2": set()}  # Round 13: nothing is dropped
    nft = {t: sum(1 for cn in ("coder1", "coder2") for d in coders[(t, cn)].values()
                  if d.get("used_fulltext") == "yes" or d["notes"].upper().startswith("FULLTEXT")) for t in skip}
    # evidence strata for T1: abstract-only (both coders and the model decided from the abstract) vs full text (any of them read it)
    ft_any = ft_stratum(kt["T1"], coders[("T1", "coder1")], coders[("T1", "coder2")])
    strata = {"abstract_only": set(kt["T1"]) - ft_any, "fulltext": ft_any}

    # ---------------- stage 1: agreement
    results, md = {}, "# Agreement report\n\nSeed 20261115, 2000 bootstrap resamples. Kappa is unweighted Cohen's kappa.\n\n"
    md += report_val + (f"\nCoder rows marked used_fulltext = yes (or notes starting FULLTEXT): T1 {nft['T1']}, T2 {nft['T2']}. "
                        f"No item is dropped. T1 strata: abstract-only {len(strata['abstract_only'])}, full text {len(strata['fulltext'])}.\n")
    for t in ("T1", "T2"):
        mt = mdl[t]
        if t == "T2":
            # add binary admitted field
            for cn in ("coder1", "coder2"):
                for d in coders[(t, cn)].values():
                    v = d["verdict"]
                    d["admitted"] = None if v in (None, "borderline") else ("yes" if v != "exclude" else "no")
            for i, m in mt.items():
                m["admitted"] = "yes" if m["verdict"] != "exclude" else "no"
            ALLOWED["T2"]["admitted"] = ["yes", "no"]
            SCORED["T2"] = ["verdict", "primary_locus", "admitted"]
        res = pair_table(t, coders[(t, "coder1")], coders[(t, "coder2")], mt, ("coder1", "coder2"), skip[t])
        if t == "T1":  # human-only field: no model counterpart
            A, B = coders[(t, "coder1")], coders[(t, "coder2")]
            ids = [i for i in A if i in B and i not in skip[t] and A[i]["operator_basis"] and B[i]["operator_basis"]]
            xa, xb = [A[i]["operator_basis"] for i in ids], [B[i]["operator_basis"] for i in ids]
            res["operator_basis"] = {"coder1 vs coder2": {"stats": stats(xa, xb, BASES), "confusion": confusion(xa, xb, BASES),
                                                          "labels": BASES, "rows": "coder1", "cols": "coder2"}}
        results[t] = res
        md += f"\n## {t}\n" + make_md_pairs(res, t)
        for cn in ("coder1", "coder2"):
            cc = collections.Counter(d["confidence"] for d in coders[(t, cn)].values())
            md += f"\n{cn} confidence distribution: {dict(cc)}\n"
    # Round 13: T1 agreement by evidence stratum (final labels; the model labels are the final labels behind the figures)
    results["T1_by_stratum"] = {}
    for sname, ids in strata.items():
        other = set(kt["T1"]) - ids
        res_s = pair_table("T1", coders[("T1", "coder1")], coders[("T1", "coder2")], mdl["T1"], ("coder1", "coder2"), other)
        results["T1_by_stratum"][sname] = res_s
        md += f"\n## T1, stratum {sname} ({len(ids)} items)\n" + make_md_pairs(res_s, "T1")
    md += "\nT1 locus_supported: the model value is derived (see key meta); items where it is not derivable are skipped in the model comparisons.\n"
    md += "T2 admitted = verdict is not exclude (borderline skipped).\n"
    (out / "agreement_report.md").write_text(md, encoding="utf-8")
    json.dump(results, open(out / "agreement.json", "w", encoding="utf-8"), indent=1)
    print(md.split("## T1")[0])
    for t in results:
        if t == "T1_by_stratum":
            continue
        for f, d in results[t].items():
            print(f"{t}/{f}")
            for pn, v in d.items():
                print(f"   {pn:20s} {fmt(v['stats'])}")

    # adjudication list
    adj_rows = []
    for t in ("T1", "T2"):
        A, B = coders[(t, "coder1")], coders[(t, "coder2")]
        for i in kt[t]:
            if i not in A or i not in B:
                continue
            for f in ("locus_supported", "grid_eligible", "fairness_dimension", "operator", "operator_basis") if t == "T1" else ("verdict", "primary_locus"):
                x, y = A[i][f], B[i][f]
                if f == "operator_basis":
                    if x != y and not (A[i]["operator"] == "UNCHARACTERIZED" and B[i]["operator"] == "UNCHARACTERIZED"):
                        adj_rows.append({"item_id": i, "task": t, "field": f, "title": A[i]["_title"],
                                         "locus_under_review": A[i]["_locus_under_review"], "abstract": A[i]["_abstract"],
                                         "coder1": x or "(blank)", "coder2": y or "(blank)"})
                    continue
                if x is not None and y is not None and x != y:
                    adj_rows.append({"item_id": i, "task": t, "field": f, "title": A[i]["_title"],
                                     "locus_under_review": A[i]["_locus_under_review"], "abstract": A[i]["_abstract"],
                                     "coder1": x, "coder2": y})
    adj_path = out / "adjudication.xlsx"
    wrote = write_adjudication(adj_path, adj_rows, a.force_adjudication) if not a.final else False
    print(f"\nHuman-human disagreements to adjudicate: {len(adj_rows)}" + (f" -> {adj_path}" if wrote else ""))
    if not a.final:
        return

    # ---------------- stage 2: human-final
    if a.fulltext and a.adjudication:
        adj_path = pathlib.Path(a.adjudication)
    adj = read_adjudication(adj_path)
    final = {"T1": {}, "T2": {}}
    problems = []
    t1_source = {}
    sfx = "_fulltext" if a.fulltext else ""
    if a.fulltext:
        ids_ft = ft_stratum(kt["T1"], coders[("T1", "coder1")], coders[("T1", "coder2")])
        ftc, fbad, _ = load_ft_coders(a, ids_ft)
        if fbad:
            raise SystemExit("Fix the full-text sheet problems above, then rerun.")
        adj_b = read_adjudication(pathlib.Path(a.ft_adjudication) if a.ft_adjudication else out / "adjudication_fulltext.xlsx")
        for i in sorted(ids_ft):
            final["T1"][i] = resolve_t1(ftc["coder1"], ftc["coder2"], adj_b, i, problems)
            t1_source[i] = "round2_fulltext"
    for t in ("T1", "T2"):
        A, B = coders[(t, "coder1")], coders[(t, "coder2")]
        fields = ("locus_supported", "grid_eligible", "fairness_dimension", "operator", "operator_basis") if t == "T1" else ("verdict", "primary_locus")
        for i in kt[t]:
            if t == "T1" and a.fulltext:
                if i in final["T1"]:
                    continue
                t1_source[i] = "round1_abstract"
            d = {}
            for f in fields:
                x, y = A[i][f], B[i][f]
                if f == "operator_basis":
                    if d.get("operator") == "UNCHARACTERIZED":
                        d[f] = None
                        continue
                if x is not None and x == y:
                    d[f] = x
                else:
                    ent = adj.get((i, t, f))
                    if ent is None or ent[0] is None:
                        problems.append((i, t, f, x, y))
                        d[f] = None
                    else:
                        if ent[0] not in ALLOWED[t][f]:
                            problems.append((i, t, f, "invalid final", ent[0]))
                        d[f] = ent[0]
            final[t][i] = d
    if problems:
        print("Cannot finalise. Unresolved or blank items:")
        for p in problems[:50]:
            print("   ", p)
        raise SystemExit("Fill every final_value in adjudication.xlsx (and fix blanks in the coder sheets), then rerun with --final.")
    for i, d in final["T2"].items():
        d["admitted"] = "yes" if d["verdict"] != "exclude" else ("no")
    ents = []
    for i, d in final["T1"].items():
        k = kt["T1"][i]
        ents.append({"paper_key": k["paper_key"], "locus": k["locus"], "cohort": k["cohort"], "grid_eligible": d["grid_eligible"],
                     "fairness_dimension": d["fairness_dimension"], "operator": d["operator"], "operator_basis": d["operator_basis"]})
    hgrids = build_grids(ents)
    json.dump(hgrids, open(out / f"figure_counts_human{sfx}.json", "w", encoding="utf-8"), indent=1)
    if a.fulltext:
        json.dump({"T1": {i: dict(d, source=t1_source[i]) for i, d in sorted(final["T1"].items())}, "T2": final["T2"]},
                  open(out / "human_final_labels_fulltext.json", "w", encoding="utf-8"), indent=1)
    mfull = json.load(open(a.figure_counts, encoding="utf-8"))
    diffs, cells = compare_grids(hgrids, mfull)

    fin_as_coder = {t: {i: dict(d) for i, d in final[t].items()} for t in final}
    fm = "# Human validation report\n\n"
    fm += f"Entries: T1 {len(final['T1'])}, T2 {len(final['T2'])}. Disagreements adjudicated: {len(adj_rows)}.\n\n"
    fm += "## Human-final vs model labels\n"
    for t in ("T1", "T2"):
        for f in SCORED[t]:
            labels = ALLOWED[t][f]
            ids = [i for i in final[t] if final[t][i].get(f) is not None and mdl[t][i].get(f) is not None and i not in skip[t]]
            x = [final[t][i][f] for i in ids]
            y = [mdl[t][i][f] for i in ids]
            s = stats(x, y, labels)
            fm += f"\n- {t}/{f}: {fmt(s)}\n"
            fm += "\n" + cm_md(confusion(x, y, labels), labels, "human-final", "model") + "\n"
    if a.fulltext:
        fm += ("\n## Provenance of T1 labels (full-text mode)\n\nAbstract-stratum items: round-1 agreements plus round-1 adjudication. "
               f"Full-text-stratum items: round-2 full-text agreements plus round-2 adjudication. Counts: {dict(collections.Counter(t1_source.values()))}.\n")
        for sn, sids in (("round2_fulltext", ids_ft), ("round1_abstract", set(kt["T1"]) - ids_ft)):
            for f in SCORED["T1"]:
                ids = [i for i in sids if final["T1"][i].get(f) is not None and mdl["T1"][i].get(f) is not None]
                s_ = stats([final["T1"][i][f] for i in ids], [mdl["T1"][i][f] for i in ids], ALLOWED["T1"][f])
                fm += f"\n- T1/{f}, human-final vs model, {sn}: {fmt(s_)}\n"
    fm += "\n## Coder agreement (stage 1)\n\n"
    for t in results:
        blocks = results[t].items() if t != "T1_by_stratum" else [
            (f"{sn}:{f}", d) for sn, rs in results[t].items() for f, d in rs.items()]
        for f, d in blocks:
            for pn, v in d.items():
                fm += f"- {t}/{f}, {pn}: {fmt(v['stats'])}\n"
    fm += "\n## Figures 8 and 9 recomputed from human-final labels\n\n"
    fm += (f"Method: same selection as `figure_counts.py` (grid_eligible = yes; one entry = one paper-locus pair; one operator per entry, "
           f"`operator` only). Compared with `{pathlib.Path(a.figure_counts).name}`: {cells} comparable values, {len(diffs)} differ.\n\n")
    if not diffs:
        fm += "**All grids reproduce the model-derived counts exactly.**\n\n"
    else:
        fm += "| section | grid | cell | model | human |\n|---|---|---|---|---|\n"
        for s_, g_, c_, mv, hv in diffs:
            fm += f"| {s_} | {g_} | {c_} | {mv} | {hv} |\n"
        fm += "\n"
    for sec in ("extended_corpus", "original_corpus"):
        ob = hgrids[sec]["operator_by_basis"]
        fm += f"### {sec} operator x operator_basis (grid entries, human-final; no model counterpart)\n\n"
        fm += "| operator | " + " | ".join(BASES + ["none"]) + " |\n" + "|---|---|---|---|---|\n"
        for o in OPS:
            fm += f"| {o} | " + " | ".join(str(ob[o][b]) for b in BASES + ["none"]) + " |\n"
        fm += "\n"
    for sec in ("extended_corpus", "original_corpus"):
        fm += f"### {sec}: {hgrids[sec]['papers']} papers, {hgrids[sec]['entries']} entries (human-final)\n\n"
        fm += grid_md(hgrids[sec]["dimension_grid"], DIMS, "Fig. 8 locus x dimension") + "\n"
        fm += grid_md(hgrids[sec]["operator_grid"], OPS, "Fig. 9 locus x operator") + "\n"
    fm += ("## Caveats\n\n- T2 is a stratified sample of 40 (20 admitted, 20 excluded, rare categories oversampled); do not read its rates as "
           "population rates.\n- Secondary operators, evidence type and the demographic flag were not human-coded; the grids use "
           "`operator` only, as figure_counts.py does.\n- Disagreement rate with the model is not an error rate: where coders and model "
           "differ, the human-final label is the better-informed estimate only to the extent that coders applied the guide.\n")
    (out / f"REPORT{sfx}.md").write_text(fm, encoding="utf-8")
    print(f"Grids: {cells} values compared, {len(diffs)} differ. Wrote REPORT{sfx}.md and figure_counts_human{sfx}.json in {out}")


if __name__ == "__main__":
    main()
