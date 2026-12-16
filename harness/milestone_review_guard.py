"""Read-only milestone review gate. See MILESTONE_REVIEW.md for the event format."""
import argparse
import json
import re
import stat
from collections import Counter
from pathlib import Path

if __package__:
    from . import state_volumes as volumes
elif __name__ == '__main__' or __name__ in ('milestone_review_guard', 'validate_records'):
    import state_volumes as volumes
else:
    from harness import state_volumes as volumes

TOKEN = re.compile(r"[A-Za-z0-9][A-Za-z0-9_./:-]{0,119}")
MODULE = re.compile(r"[A-Za-z0-9][A-Za-z0-9_-]{0,99}")
SETTINGS = ("ACTIVITY_INTERVAL", "NO_PROGRESS_INTERVAL", "FULL_INTERVAL")
CATEGORIES = set("plan replan design investigate build test fix integrate completion".split())
EXCLUSIONS = set("administration backup status waiting support".split())
ADVANCES = set("criterion output decision dependency increment executable removed".split())
QUALITY = {
    "unnecessary": {"proof"},
    "covered": {"proof"},
    "premature": {"why", "owner", "due", "proof"},
    "simplifiable": {"alternative", "proof"},
    "essential": {"why"},
    "scope-reduction": {"brief"},
}


class Gap(ValueError):
    pass


class LinkedRecord(Gap):
    def __init__(self, path):
        super().__init__("multiple hard links")
        # Called only on the two fixed root files or a validated public module name.
        self.record = (f"modules/{path.parent.name}/STATE.md"
                       if path.name == "STATE.md" else path.name)


def require(condition, reason):
    if not condition:
        raise Gap(reason)


def plain(path, directory=False):
    info = path.lstat()
    require(not getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT,
            "linked path")
    if directory:
        require(stat.S_ISDIR(info.st_mode), "unsafe directory")
    else:
        require(stat.S_ISREG(info.st_mode), "unsafe record")
        if info.st_nlink > 1:
            raise LinkedRecord(path)
        require(info.st_nlink == 1, "unsafe record")


def read(path):
    plain(path)
    return path.read_text(encoding="utf-8-sig")


def intervals(root):
    lines = read(root / "PROJECT_RULES.md").splitlines()
    values = []
    for setting in SETTINGS:
        key = "MILESTONE_REVIEW_" + setting
        matches = [s.strip() for s in lines if s.strip().startswith(key)]
        require(len(matches) == 1, "missing or repeated setting")
        m = re.fullmatch(key + r"\s*=\s*([1-9][0-9]{0,8})", matches[0])
        require(m, "bad setting")
        values.append(int(m[1]))
    require(values[2] % values[0] == 0, "incompatible intervals")
    return values


def unique(pairs):
    require(len(dict(pairs)) == len(pairs), "duplicate field")
    return dict(pairs)


def records(root, milestone):
    modules = root / "modules"
    plain(modules, True)
    sealed = volumes.audit(root)
    for module in modules.iterdir():
        if not volumes.public_module(module.name):
            continue
        # Enumerate only public, ordinary module directories. Never follow a link.
        if module.is_symlink() or module.is_junction():
            raise Gap("linked module")
        if not module.is_dir():
            continue
        plain(module, True)
        path = module / "STATE.md"
        try:
            path.lstat()
        except FileNotFoundError:
            continue
        headings = Counter()
        entries = []
        fence = None
        content = (sealed[module.name][0].decode("utf-8-sig")
                   if module.name in sealed else read(path))
        for line in content.splitlines():
            line = line.strip()
            if fence:
                if re.fullmatch(re.escape(fence[0]) + "{%d,}" % len(fence), line):
                    fence = None
                continue
            match = re.match(r"(^~{3,}|^\x60{3,})", line)
            if match:
                fence = match[1]
                continue
            if re.match(r"^#{1,6} ", line):
                title = line.split(" ", 1)[1].lower().strip()
                headings[re.sub(r"\s+", "-", re.sub(r"[^\w -]", "", title))] += 1
            if not re.match(r"^MR(?:\d|\s)", line):
                continue
            require(line.startswith("MR1 ") and len(line) <= 4096, "bad event header")
            row = json.loads(line[4:], object_pairs_hook=unique)
            require(isinstance(row, list) and len(row) >= 5 and
                    isinstance(row[0], str) and TOKEN.fullmatch(row[0]), "bad event")
            if row[0] == milestone:
                entries.append(row)
        require(not fence or not entries, "unclosed evidence fence")
        for _, seq, kind, identity, anchor, *args in entries:
            require(type(seq) is int and seq >= 0 and all(
                isinstance(x, str) and TOKEN.fullmatch(x) for x in (kind, identity, anchor)
            ), "bad event fields")
            require(headings[anchor] == 1, "missing or ambiguous local evidence")
            yield seq, kind, identity, f"modules/{module.name}/STATE.md#{anchor}", args


def quality(items, deferred):
    require(isinstance(items, list), "quality assessment missing")
    seen = set()
    for item in items:
        require(isinstance(item, dict) and all(
            isinstance(v, str) and v.strip() and v.strip().lower() not in {"?", "-", "tbd", "unknown"}
            for v in item.values()), "incomplete protection")
        choice = item.get("class")
        require(choice in QUALITY and set(item) == QUALITY[choice] | {"class", "obligation"},
                "missing or extra quality fields")
        key = item["obligation"]
        require(key not in seen, "conflicting disposition")
        seen.add(key)
        if choice == "premature":
            require(deferred.setdefault(key, item["due"]) == item["due"], "changed deferral trigger")


def interval_set(fields):
    require(len(fields) == 3 and all(isinstance(x, str) and re.fullmatch(r"[1-9][0-9]{0,8}", x)
                                     for x in fields), "unknown interval history")
    values = list(map(int, fields))
    require(values[2] % values[0] == 0, "incompatible intervals")
    return values


def outcome_activity(rows, outcomes):
    """Summarise exact keys from the already validated stream, without inferring value."""
    wanted = {outcomes} if isinstance(outcomes, str) else set(outcomes)
    if not wanted:
        return {}
    starts = {identity: args for _, kind, identity, _, args in rows
              if kind in {"start", "interim"} and args[0] in CATEGORIES and args[1] in wanted}
    missing = wanted.difference(args[1] for args in starts.values())
    if missing:
        # Avoid a misleading partial total or echoing unrecognised user input.
        return dict(unmatched_keys=len(missing))

    finishes = [(seq, starts[identity][0], args[0], args[1])
                for seq, kind, identity, _, args in rows if kind == "finish" and identity in starts]
    return dict(finishes=len(finishes), first_finish=finishes[0][0], last_finish=finishes[-1][0],
                categories=Counter(row[1] for row in finishes),
                results=Counter(row[2] for row in finishes),
                advances=Counter(row[3] for row in finishes))


def derive(root, milestone, known, *, outcomes=()):
    require(TOKEN.fullmatch(milestone), "invalid milestone")
    current = intervals(root)
    rows = sorted(records(root, milestone), key=lambda r: r[0])
    require(rows and rows[0][1] == "baseline", "missing baseline")
    # The first amendment carries the verified original triple for legacy baselines.
    changes = [args for _, kind, _, _, args in rows if kind == "intervals"]
    step, limit, full = interval_set(changes[0][:3]) if changes else current
    ids, finished, credit, reasons = set(), set(), set(), set()
    deferred = {}
    total = since = streak = reviews = 0
    active = previous_replan = None
    inline_due = False
    interrupted = set()
    recovery = {}
    exception = None
    after_cutoff = 0
    replan_after_cutoff = None
    return_due = False
    for index, (seq, kind, identity, evidence, args) in enumerate(rows):
        require(seq == index, "sequence gap or duplicate")
        if return_due:
            require(kind == "replace", "review return required")
        if exception:
            require(kind in ({"finish"} if exception["started"] else {"interim", "cancel"}),
                    "exception scope mismatch")
        if kind in {"baseline", "start", "signal", "inline", "replace", "intervals", "exception"}:
            require(identity not in ids, "repeated identity")
            ids.add(identity)
        if kind != "review":
            require(all(isinstance(x, str) and (TOKEN.fullmatch(x) or
                        (x == "-" and kind == "finish" and i == 2)) for i, x in enumerate(args)),
                    "invalid arguments")
        if kind == "baseline":
            require(index == 0 and len(args) in (1, 4) and args[0] in ("new", "self", "independent"),
                    "bad baseline")
            if len(args) == 4:
                require(interval_set(args[1:]) == [step, limit, full], "unknown interval history")
            last_review = evidence
            review_evidence = {evidence}
        elif kind == "intervals":
            require(not active and not reasons and not inline_due, "unsafe interval boundary")
            require(re.fullmatch(r"DB-[0-9]+", identity) and len(args) == 6
                    and interval_set(args[:3]) == [step, limit, full], "unknown interval history")
            step, limit, full = interval_set(args[3:])
        elif kind == "signal":
            require(not active and len(args) == 1 and args[0] in
                    {"effort", "blocked", "exit", "owner"}, "bad signal")
            reasons.add(args[0])
        elif kind == "start":
            require(not active and len(args) == 2, "overlap or bad start")
            category, outcome = args
            require(category in CATEGORIES | EXCLUSIONS | {"review"}, "bad category")
            if category == "review":
                require(reasons, "review lacks a trigger")
            if category in CATEGORIES:
                require(not reasons, "delivery crossed due review")
                require(not inline_due, "missed inline check")
            active = (identity, evidence.split("#")[0], index)
            if category == "review":
                review_start = evidence
        elif kind == "exception":
            # An explicit, single-use reservation, never a normal delivery permission.
            require(active and category == "review" and not interrupted and not after_cutoff
                    and len(args) == 5 and args[:2] == [active[0], "stopped"]
                    and re.fullmatch(r"DB-[0-9]+", args[2])
                    and all(x.lower() not in ("unknown", "none", "tbd") for x in args[3:])
                    and evidence.split("#")[0] == active[1] and evidence != review_start
                    and evidence not in review_evidence, "invalid owner exception")
            exception = dict(launch=identity, decision=args[2], outcome=args[3],
                             expiry=args[4], started=False)
            review_evidence.add(evidence)
        elif exception:
            require(identity == exception["launch"] and evidence.split("#")[0] == active[1],
                    "exception scope mismatch")
            if kind == "interim":
                require(len(args) == 2 and args[0] in CATEGORIES and args[1] == exception["outcome"],
                        "exception scope mismatch")
                exception["started"] = True
                if args[0] == "replan":
                    replan_after_cutoff = args[1]
            else:
                if kind == "finish":
                    require(len(args) == 3 and args[0] in {"done", "blocked", "failed", "abandoned"}
                            and args[1:] == ["none", "-"], "exception cannot grant credit")
                    finished.add(identity)
                    total += 1
                    since += 1
                    streak += 1
                    after_cutoff = 1
                else:
                    require(args == ["unused"], "invalid cancellation")
                review_evidence.add(evidence)
                return_due = True
                exception = None
        elif kind in {"interim", "cancel"}:
            raise Gap("missing owner exception")
        elif kind == "replace":
            require(active and category == "review" and args == [active[0], "stopped"]
                    and evidence.split("#")[0] == active[1] and evidence != review_start
                    and evidence not in review_evidence, "invalid review replacement")
            interrupted.add(active[0])
            review_evidence.update((review_start, evidence))
            active = (identity, active[1], active[2])
            return_due = False
        elif kind == "inline":
            require(not active and not args and not reasons and inline_due, "invalid inline check")
            inline_due = False
        elif kind in {"finish", "review"}:
            require(active and active[:2] == (identity, evidence.split("#")[0]), "unmatched result")
            if kind == "review":
                require(category == "review" and len(args) == 3 and
                        type(args[0]) is int and args[0] == active[2] - 1 and
                        args[1] in ("self", "independent") and reasons, "invalid review boundary")
                quality(args[2], deferred)
                if interrupted:
                    require(args[1] == "independent", "replacement requires independent review")
                    finished.update(interrupted)
                    interrupted.clear()
                require(evidence not in review_evidence, "stale review evidence")
                review_evidence.add(evidence)
                last_review = evidence
                # The replacement reviews through the original cutoff only.
                since = streak = after_cutoff
                after_cutoff = 0
                inline_due = bool(since and since % step == 0)
                reviews += 1
                previous_replan = replan_after_cutoff
                replan_after_cutoff = None
                reasons.clear()
                if streak >= limit:
                    reasons.add("no-progress")
                if since >= full:
                    reasons.add("interval")
            elif category in EXCLUSIONS:
                require(args == ["excluded", "none", "-"], "bad exclusion")
            else:
                require(category in CATEGORIES and len(args) == 3, "bad finish")
                result, advance, ref = args
                require(result in {"done", "failed", "blocked", "abandoned"}, "bad result")
                total += 1
                since += 1
                inline_due = since % step == 0
                if advance == "none":
                    streak += 1
                else:
                    require(advance in ADVANCES and ref != "-" and
                            (ref, evidence) not in credit, "invalid or repeated credit")
                    credit.add((ref, evidence))
                    streak = 0
                # The outcome remains unresolved until there is an executable step.
                if category == "replan" and advance != "executable":
                    if previous_replan == outcome:
                        reasons.add("replanning")
                    previous_replan = outcome
                else:
                    previous_replan = None
                if streak >= limit:
                    reasons.add("no-progress")
                if since >= full:
                    reasons.add("interval")
            finished.add(identity)
            active = None
        else:
            raise Gap("unknown event")
    require([step, limit, full] == current, "intervals disagree with project settings")
    if exception:
        require(not exception["started"], "unfinished exception activity")
        recovery = dict(exception_only=exception["launch"], cutoff=active[2]-1,
                        authority=exception["decision"], outcome=exception["outcome"],
                        expiry=exception["expiry"])
    elif return_due:
        recovery = dict(stopped_review=active[0], cutoff=active[2]-1)
    elif active:
        require(interrupted, "unfinished activity or review")
        # A reserved replacement can only finish the same outstanding review.
        recovery = dict(recovery_only=active[0], cutoff=active[2] - 1)
    require(set(known) <= finished, "known result absent")
    position = f"MR-POS {milestone} {index} {total} {since} {streak} {reviews}"
    displayed = [s.strip() for s in read(root / "STATUS.md").splitlines()
                 if s.strip().startswith("MR-POS ")]
    stale = displayed != [position]
    result = dict(decision="RECONCILE" if stale or return_due else "REVIEW" if reasons else "ALLOW",
                  reasons=(["stale display"] if stale else []) +
                          (["review return required"] if return_due else []) + sorted(reasons),
                  position=position, last_review=last_review, total=total, since=since,
                  without_advance=streak, reviews=reviews, next_seq=index + 1,
                  inline=inline_due and not reasons, **recovery)
    if outcomes and result["decision"] != "RECONCILE":
        result["outcome_activity"] = outcome_activity(rows, outcomes)
    return result


def check(root, milestone, known=(), *, outcomes=()):
    try:
        return derive(root, milestone, known, outcomes=outcomes)
    except LinkedRecord as exc:
        return dict(decision="RECONCILE", reasons=[str(exc)], record=exc.record)
    except volumes.Invalid as exc:
        return dict(decision="RECONCILE", reasons=[str(exc)])
    except Gap as exc:
        return dict(decision="RECONCILE", reasons=[str(exc)])
    except (ValueError, OSError, TypeError, RecursionError, OverflowError):
        return dict(decision="RECONCILE", reasons=["invalid or unreadable record"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("milestone")
    parser.add_argument("--known", action="append", default=[])
    parser.add_argument("--outcome", action="append", default=[], metavar="KEY",
                        help="summarise delivery finishes for one outcome, repeat for verified aliases")
    options = parser.parse_args()
    result = check(Path.cwd(), options.milestone, options.known, outcomes=options.outcome)
    print(json.dumps(result))
    raise SystemExit({"ALLOW": 0, "REVIEW": 10, "RECONCILE": 20}[result["decision"]])
