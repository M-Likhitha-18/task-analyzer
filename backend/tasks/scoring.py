from datetime import date
from dateutil.parser import parse

class ScoringError(Exception):
    pass

def days_until(d):
    if d is None:
        return None
    try:
        due = parse(d).date() if isinstance(d, str) else d
    except:
        return None
    return (due - date.today()).days

def detect_cycle(tasks):
    graph = {t["id"]: set(t.get("dependencies", [])) for t in tasks}
    visited = {}

    def dfs(n):
        if n in visited:
            return visited[n] == 1
        visited[n] = 1
        for c in graph.get(n, []):
            if c in graph and dfs(c):
                return True
        visited[n] = 2
        return False

    return any(dfs(n) for n in graph)

def compute_scores(tasks, strategy="smart"):
    if detect_cycle(tasks):
        raise ScoringError("Circular dependency detected")

    prepared = []
    for t in tasks:
        t = dict(t)
        t.setdefault("estimated_hours", 1.0)
        try:
            t["estimated_hours"] = float(t["estimated_hours"])
        except:
            t["estimated_hours"] = 1.0

        t.setdefault("importance", 5)
        try:
            t["importance"] = max(1, min(10, int(t["importance"])))
        except:
            t["importance"] = 5

        t.setdefault("dependencies", [])
        prepared.append(t)

    urg = {}
    for t in prepared:
        d = days_until(t.get("due_date"))
        if d is None:
            u = 0
        elif d < 0:
            u = 1
        else:
            u = max(0, min(1, (30 - d) / 30))
        urg[t["id"]] = u

    imp = {t["id"]: (t["importance"] - 1) / 9 for t in prepared}

    eff = {}
    for t in prepared:
        h = t["estimated_hours"]
        if h <= 0.5:
            e = 1
        elif h >= 8:
            e = 0
        else:
            e = (8 - h) / 7.5
        eff[t["id"]] = e

    rev = {t["id"]: 0 for t in prepared}
    for t in prepared:
        for d in t["dependencies"]:
            if d in rev:
                rev[d] += 1
    maxd = max(rev.values()) if rev else 0
    dep = {k: (v / maxd) if maxd else 0 for k, v in rev.items()}

    weights = {
        "fastest":  {"urgency": .15, "importance": .15, "effort": .6, "dependency": .1},
        "impact":   {"urgency": .2, "importance": .6, "effort": .05,"dependency": .15},
        "deadline": {"urgency": .7, "importance": .15,"effort": .05,"dependency": .1},
        "smart":    {"urgency": .35,"importance": .35,"effort": .15,"dependency": .15},
    }.get(strategy, {"urgency": .35,"importance": .35,"effort": .15,"dependency": .15})

    results = []
    for t in prepared:
        u = urg[t["id"]]
        i = imp[t["id"]]
        e = eff[t["id"]]
        d = dep[t["id"]]

        score = (
            weights["urgency"] * u +
            weights["importance"] * i +
            weights["effort"] * e +
            weights["dependency"] * d
        ) * 100

        expl = []
        if u >= .75: expl.append("Urgent")
        if i >= .75: expl.append("High importance")
        if e >= .75: expl.append("Quick win")
        if d >= .5:  expl.append("Blocks others")
        if not expl: expl.append("Balanced priority")

        out = dict(t)
        out["score"] = round(score, 2)
        out["explanation"] = ", ".join(expl)
        results.append(out)

    return sorted(results, key=lambda x: x["score"], reverse=True)
