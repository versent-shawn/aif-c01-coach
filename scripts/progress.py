#!/usr/bin/env python3
"""AIF-C01 progress indicator: compares the learner's answer log with the topic blueprint.

Log: CSV with header `date,set,topic,correct,guessed`, one row per answered question (flags are 1/0).
Usage: progress.py [LOG]      default LOG is ./aif-c01-practice/log.csv
       progress.py --selftest
"""
import csv
import re
import sys
import tempfile
from collections import defaultdict
from pathlib import Path

BLUEPRINT = Path(__file__).resolve().parent.parent / "references" / "blueprint.md"
WEIGHTS = {1: 20, 2: 24, 3: 28, 4: 14, 5: 14}
NAMES = {1: "Fundamentals of AI and ML", 2: "Fundamentals of GenAI", 3: "Applications of FMs",
         4: "Responsible AI", 5: "Security and governance"}
MOCK_BAR = 85  # solid mock score needed before booking (exam-guide.md)
ROW = re.compile(r"^\| (\d\d\.\d+) \| (.+?) \| (🔥)? *\|$")


def load_topics():
    topics, dom = {}, None
    for line in BLUEPRINT.read_text(encoding="utf-8").splitlines():
        if m := re.match(r"## Domain (\d)", line):
            dom = int(m.group(1))
        elif m := ROW.match(line):
            topics[m.group(1)] = {"title": m.group(2), "hot": bool(m.group(3)), "domain": dom}
    return topics


def status(solids):
    """solids: per-attempt flags (correct and not guessed), oldest first."""
    if not solids:
        return "not started"
    if not solids[-1]:
        return "weak"
    return "mastered" if len(solids) > 1 and solids[-2] else "learning"


def compute(rows, topics):
    hist, sets, unknown = defaultdict(list), {}, set()
    for r in rows:
        t = r["topic"].strip()
        if t not in topics:
            unknown.add(t)
            continue
        correct = r["correct"].strip() == "1"
        solid = correct and r.get("guessed", "0").strip() != "1"
        hist[t].append(solid)
        s = sets.setdefault((r["date"].strip(), r["set"].strip()), [0, 0, 0])
        s[0] += correct
        s[1] += solid
        s[2] += 1
    st = {t: status(hist[t]) for t in topics}
    doms = {}
    for d in WEIGHTS:
        ids = [t for t in topics if topics[t]["domain"] == d]
        cov = [t for t in ids if st[t] != "not started"]
        hot = [t for t in ids if topics[t]["hot"]]
        doms[d] = {
            "total": len(ids), "covered": len(cov),
            "mastered": sum(st[t] == "mastered" for t in ids),
            "hot": len(hot), "hot_mastered": sum(st[t] == "mastered" for t in hot),
            "acc": (sum(hist[t][-1] for t in cov) / len(cov)) if cov else None,
        }
    seen = [d for d in doms if doms[d]["acc"] is not None]
    readiness = (sum(WEIGHTS[d] * doms[d]["acc"] for d in seen) / sum(WEIGHTS[d] for d in seen)) if seen else None
    hot_ids = [t for t in topics if topics[t]["hot"]]
    mocks = [(k, v) for k, v in sets.items() if "mock" in k[1].lower()]
    rank = lambda t: (not topics[t]["hot"], -WEIGHTS[topics[t]["domain"]], t)
    return {
        "status": st, "hist": hist, "doms": doms, "readiness": readiness, "sets": sets, "unknown": unknown,
        "answered": sum(len(v) for v in hist.values()),
        "hot_total": len(hot_ids), "hot_mastered": sum(st[t] == "mastered" for t in hot_ids),
        "hot_started": sum(st[t] != "not started" for t in hot_ids),
        "last_mock": mocks[-1] if mocks else None,
        "weak": sorted((t for t in topics if st[t] == "weak"), key=rank),
        "hot_new": sorted((t for t in hot_ids if st[t] == "not started"), key=rank),
    }


def stage(c):
    if not c["answered"]:
        return "0 Diagnose: start with a 20-question diagnostic"
    if c["last_mock"]:
        (_, name), (_, solid, n) = c["last_mock"]
        if 100 * solid / n >= MOCK_BAR:
            return "5 Ready: book the exam and switch to last-day revision"
        return f"4 Mock: last mock below {MOCK_BAR}%, practise the weak topics, then take a fresh mock"
    if c["hot_started"] >= 0.8 * c["hot_total"]:
        return "4 Mock: most 🔥 topics practised, take a 50-question mock"
    return "2-3 Learn and practise: work through weak and not-started 🔥 topics"


def bar(frac, width=20):
    n = round(frac * width)
    return "█" * n + "░" * (width - n)


def render(c, topics):
    out = [f"AIF-C01 progress: {len(c['sets'])} sets, {c['answered']} questions answered", ""]
    hm, ht = c["hot_mastered"], c["hot_total"]
    out.append(f"🔥 topics mastered  {bar(hm / ht)} {hm}/{ht}")
    if c["readiness"] is not None:
        out.append(f"Readiness          {bar(c['readiness'])} {c['readiness']:.0%}  (weighted accuracy, latest attempt per topic)")
    if c["last_mock"]:
        (date, name), (right, solid, n) = c["last_mock"]
        out.append(f"Latest mock        {date} {name}: {right}/{n} ({right / n:.0%}), solid {solid}/{n} ({solid / n:.0%}); bar {MOCK_BAR}%")
    out += [f"Stage              {stage(c)}", "",
            f"{'Domain':<34} {'Weight':>6} {'Covered':>8} {'Mastered':>9} {'Hot mastered':>13}  Accuracy"]
    for d, s in c["doms"].items():
        acc = f"{bar(s['acc'], 10)} {s['acc']:.0%}" if s["acc"] is not None else "-"
        out.append(f"{'D%d %s' % (d, NAMES[d]):<34} {WEIGHTS[d]:>5}% {s['covered']:>4}/{s['total']:<3} {s['mastered']:>9} "
                   f"{s['hot_mastered']:>9}/{s['hot']:<3}  {acc}")
    if c["weak"]:
        out += ["", "Weak topics (practise next):"]
        for t in c["weak"][:8]:
            h = c["hist"][t]
            out.append(f"  {'🔥 ' if topics[t]['hot'] else '   '}{t} {topics[t]['title']}  ({sum(h)}/{len(h)} solid, last missed)")
    if c["hot_new"]:
        out += ["", f"🔥 topics not started ({len(c['hot_new'])}): " + ", ".join(c["hot_new"])]
    if c["unknown"]:
        out += ["", "Unknown topic IDs in the log (ignored): " + ", ".join(sorted(c["unknown"]))]
    out += ["", "Legend: mastered = last two attempts right without guessing; weak = last attempt wrong or guessed."]
    return "\n".join(out)


def selftest():
    topics = load_topics()
    assert len(topics) == 137 and sum(t["hot"] for t in topics.values()) == 52, "blueprint changed"
    log = "date,set,topic,correct,guessed\n" + "\n".join([
        "2026-12-01,diagnostic,06.3,0,0", "2026-12-01,diagnostic,06.2,1,1", "2026-12-01,diagnostic,12.3,1,0",
        "2026-12-01,diagnostic,99.9,1,0", "2026-12-02,topic-06,06.3,1,0", "2026-12-02,topic-06,06.3,1,0",
        "2026-12-03,mock,01.3,1,0", "2026-12-03,mock,02.2,0,0"])
    with tempfile.NamedTemporaryFile("w", suffix=".csv", delete=False) as f:
        f.write(log)
    c = compute(list(csv.DictReader(open(f.name, encoding="utf-8"))), topics)
    st = c["status"]
    assert (st["06.3"], st["06.2"], st["12.3"], st["01.1"]) == ("mastered", "weak", "learning", "not started"), st
    assert c["unknown"] == {"99.9"} and c["answered"] == 7
    assert c["last_mock"][1] == [1, 1, 2] and stage(c).startswith("4 Mock: last mock below")
    assert c["weak"] == ["02.2", "06.2"] and c["doms"][1]["covered"] == 4
    render(c, topics)
    assert stage(compute([], topics)).startswith("0 Diagnose")
    print("OK")


if __name__ == "__main__":
    if sys.argv[1:] == ["--selftest"]:
        selftest()
    else:
        path = Path(sys.argv[1] if len(sys.argv) > 1 else "aif-c01-practice/log.csv")
        rows = list(csv.DictReader(open(path, encoding="utf-8"))) if path.exists() else []
        topics = load_topics()
        print(render(compute(rows, topics), topics))
