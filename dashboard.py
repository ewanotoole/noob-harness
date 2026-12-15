"""Serve the dashboard beside this file. Only the rendered page is accessible."""
from collections import defaultdict
from html import escape
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import re
import webbrowser

from harness.validate_records import ledger_tables
from harness import state_volumes

ROOT = Path(__file__).resolve().parent
COMPLETE = re.compile(r"^(?:done|complete[d]?|accepted|implemented)\b", re.I)


def clean(value):
    return re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", value).replace("**", "").replace("`", "").strip()


def placeholder(value):
    return not value or bool(re.fullmatch(r"\[[^\]]+\]", value.strip()))


def read(root, relative):
    file = (root / relative).resolve()
    if file.is_relative_to(root) and file.is_file():
        return file.read_text(encoding="utf-8-sig")
    return ""


def tables(text):
    rows = []
    for line in [*text.splitlines(), ""]:
        if line.strip().startswith("|"):
            rows.append([clean(cell) for cell in line.strip().strip("|").split("|")])
        elif rows:
            if len(rows) >= 2 and all(re.fullmatch(r":?-+:?", c) for c in rows[1]):
                headers = [c.lower().split(" (")[0] for c in rows[0]]
                for cells in rows[2:]:
                    yield dict(zip(headers, cells))
            rows = []


def milestones(text):
    result = []
    current = None
    level = 0
    for line in text.splitlines():
        head = re.match(r"^(#{1,6})\s+(.*)", line)
        if head:
            match = re.fullmatch(r"(M\d+)\s*[—–:-]\s*(.+?)(?:\s+\(([^)]+)\))?", head[2])
            if match:
                level = len(head[1])
                current = {"name": f"{match[1]} · {match[2]}", "state": match[3] or "", "checks": []}
                if not placeholder(match[2]):
                    result.append(current)
            elif len(head[1]) <= level:
                current = None
        check = re.match(r"\s*[-*] \[([ xX~!-])\] (.+)", line)
        if current and check and not placeholder(check[2]):
            current["checks"].append((check[1].lower(), clean(check[2])))
        elif current and current["checks"] and re.match(r"^\s{4,}\S", line):
            flag, label = current["checks"][-1]
            current["checks"][-1] = (flag, label + " " + clean(line))
    return result


def detail(title, content):
    return f'<details class="item"><summary>{escape(title)}</summary>{content}</details>'


def para(text):
    return "<p>" + escape(text) + "</p>"


def render(root):
    try:
        state_volumes.audit(root)
    except (ValueError, OSError):
        return "<h1>History verification incomplete</h1><p>Check the sealed module records before relying on progress.</p>"
    status = read(root, "STATUS.md")
    fields = {k.strip(":"): clean(v) for k,v in re.findall(r"^- \*\*(.+?)\*\*\s*(.*)$", status, re.M)}
    roadmap = milestones(read(root, "ROADMAP.md"))
    ledgers, active = [], []
    for path in sorted((root / "modules").glob("*/IMPLEMENTATION_PLAN.md")):
        for table in ledger_tables(read(root, path.relative_to(root))):
            rows = []
            for _, row in table['rows']:
                task, status = clean(row['id']), clean(row['status'])
                outcome = clean(row.get('outcome', ''))
                review = bool(re.search(r'(?:^|\s)(?:TC|VC|HC|AC)$', task, re.I))
                if review:
                    task += ' · Completion review'
                elif (table['scope'] == 'active' and not re.match(r'^(refined|deferred|historical)\b', status, re.I)
                      and 'coverage parent' not in outcome.lower()):
                    active.append(status)
                rows.append('<div class="item"><h3>' + escape(task) + ' <span class="tag">' +
                            escape(status) + '</span></h3>' + para(outcome or 'Outcome not recognised') + '</div>')
            label = f"{path.parent.name} · {table['scope'].title()} · {clean(table['title'])}"
            label += f" · {len(rows)} entries"
            if table['skipped']:
                label += f" · {len(table['skipped'])} unparsed"
            ledgers.append(detail(label, ''.join(rows)))
    tally = f"{sum(bool(COMPLETE.match(status)) for status in active)} / {len(active)}" if active else 'None marked'
    flags = {"x":"Complete", " ":"Open", "~":"In progress", "!":"Blocked", "-":"Deferred"}
    road_parts = []
    finished = 0
    for m in roadmap:
        checks = m["checks"]
        n = sum(flag == "x" for flag, _ in checks)
        state = m["state"] or ("Complete" if checks and n == len(checks) else "Blocked" if any(f=="!" for f,_ in checks) else "In progress" if n or any(f=="~" for f,_ in checks) else "Not started")
        finished += bool(COMPLETE.match(state))
        body = f'<div class="row"><h3>{escape(m["name"])}</h3><span class="tag">{escape(state)}</span></div>'
        if checks:
            body += f'<progress aria-label="Checklist completion" value="{n}" max="{len(checks)}"></progress>'
            body += detail(f"{n} of {len(checks)} checklist items", "<ul>"+"".join(f"<li>{flags[f]} · {escape(c)}</li>" for f,c in checks)+"</ul>")
        road_parts.append('<div class="item">'+body+'</div>')
    requirement_groups = defaultdict(list)
    for row in tables(read(root,"docs/requirements/REQUIREMENTS.md")):
        priority = row.get("priority","").split()
        desc = row.get("requirement","")
        if priority and desc and not placeholder(desc) and not COMPLETE.match(row.get("status","")):
            requirement_groups[priority[0].title()].append((row.get("id",""),desc,row.get("status") or "Acceptance unrecorded"))
    requirement_html = ""
    for priority in sorted(requirement_groups,key=lambda p: {"Must":0,"Should":1,"Could":2}.get(p,3)):
        items = requirement_groups[priority]
        requirement_html += detail(f"{priority} · {len(items)}", "<ul>"+"".join(f"<li><strong>{escape(i)}</strong> {escape(d)} · {escape(s)}</li>" for i,d,s in items)+"</ul>")
    ledgers = para("Only explicitly active ledger tasks enter the total. Review, historical, deferred "
                   "and unclassified work are shown separately. Check the plan for unsupported formats.") + ''.join(ledgers)
    requirement_html = para("Partial coverage of priority tables only. Check the requirements for prose "
                            "and acceptance evidence.") + requirement_html
    pending = fields.get("Pending decision","")
    metrics = [("Milestones complete",f"{finished} / {len(roadmap)}"),("Active build tasks",tally),("Owner decision","Unrecorded" if placeholder(pending) else "None" if re.match(r"^None\b",pending,re.I) else "Pending")]
    project = fields.get("Project and purpose",fields.get("Project",""))
    html = '<div class="eyebrow">Owner overview</div><h1>Project overview</h1>'
    for value in (project,fields.get("Stage / overall status",fields.get("Stage","")),fields.get("Availability","")):
        if not placeholder(value):
            html += para(value)
    html += '<div class="metrics">'+''.join(f'<div class="metric"><h3>{k}</h3><b>{v}</b></div>' for k,v in metrics)+'</div>'
    html += '<div class="next"><div class="eyebrow">Next action</div>'+para(fields.get("Single next action") or "Awaiting project status.")+'</div>'
    html += '<div class="columns"><section class="panel"><h2>Milestone roadmap</h2>'+(''.join(road_parts) or para("No milestones recorded."))+'</section>'
    html += '<section class="panel" style="margin:0"><h2>Module task ledgers</h2>'+(ledgers or para("No module tasks recorded yet."))+'</section></div>'
    html += '<section class="panel"><h2>Outstanding requirements</h2>'+(requirement_html or para("No open, prioritised requirements recorded in the requirements tables."))+'</section>'
    evidence = "".join(detail(k,para(fields[k])) for k in ("Verification","Recovery","Limits and backup","Open gates","Blockers / owner attention","Pending decision") if not placeholder(fields.get(k,"")))
    html += '<section class="panel"><h2>Project records</h2>'+evidence+'</section>'
    template = read(root,"dashboard.html")
    before, body = template.split("<!-- dashboard -->",1)
    name = fields.get("Project name", "")
    if placeholder(name):
        name = re.split(r"\s+[—–-]\s+|:\s+|\s+\|\s+", project, maxsplit=1)[0].strip()
    if placeholder(name):
        name = root.name
    before = re.sub(r"<!-- project name -->.*?<!-- /project name -->", lambda _: escape(name), before, count=1)
    return before + html + body.split("<!-- /dashboard -->",1)[1]


class Dashboard(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.headers.get("Host") != f"127.0.0.1:{self.server.server_port}" or self.path not in ("/","/dashboard.html"):
            self.send_error(404)
            return
        try:
            data = render(ROOT).encode()
        except (OSError, UnicodeError, ValueError):
            self.send_error(503,"Could not read dashboard records. Check the files and refresh.")
            return
        self.send_response(200)
        self.send_header("Content-Type","text/html; charset=utf-8")
        self.send_header("Content-Length",str(len(data)))
        self.send_header("Cache-Control","no-store")
        self.send_header("Content-Security-Policy","default-src 'none'; style-src 'unsafe-inline'; frame-ancestors 'none'")
        self.end_headers()
        self.wfile.write(data)


if __name__ == "__main__":
    with ThreadingHTTPServer(("127.0.0.1",0),Dashboard) as server:
        url = f"http://127.0.0.1:{server.server_port}/dashboard.html"
        print(f"Dashboard: {url}\nKeep this window open. Press Ctrl+C to close.",flush=True)
        webbrowser.open(url)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass
