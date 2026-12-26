"""Check observable conversation events, never grant tool permissions."""


class TraceViolation(ValueError):
    """A recorded turn contradicts a collaboration rule."""


def require(condition, explanation):
    if not condition:
        raise TraceViolation(explanation)


def check_trace(events):
    """Events are recorded by a reviewer, not inferred from free-form model text."""
    mode = None
    pending_upgrade = False
    declined = False
    answered = set()
    known = set()
    risky = False
    route = "direct"
    planned = approved = delivered = executed = exported = False
    audited = memory_consent = False
    pending_choice = None
    levels = ("medium", "format", "style")
    for event in events:
        kind, _, value = event.partition(":")
        if pending_upgrade and kind not in {"accept", "decline", "ack"}:
            raise TraceViolation("Wait for a version decision")
        if pending_choice and kind not in {"choose", "ack"}:
            raise TraceViolation("Wait for the current delivery choice")
        if kind == "start":
            require(mode is None and value in ("lite", "pro", "simple", "skip"), "Invalid start")
            mode = value
        elif mode is None:
            raise TraceViolation("Missing start")
        elif kind == "risk":
            risky = True
        elif kind == "offer":
            require(mode == "lite" and not declined, "Repeated or invalid upgrade")
            pending_upgrade = True
        elif kind in {"accept", "decline"}:
            require(pending_upgrade, "Missing upgrade offer")
            pending_upgrade = False
            declined = kind == "decline"
            if not declined:
                mode = "pro"
            planned = approved = False
        elif kind == "known":
            require(bool(value), "Missing known fact")
            known.add(value)
        elif kind == "answer":
            require(value and value not in answered | known, "Invalid or repeated decision")
            answered.add(value)
        elif kind == "options":
            missing = [level for level in levels if level not in known]
            require(missing and missing[0] == value, "Delivery level already chosen or out of order")
            pending_choice = value
        elif kind == "choose":
            require(pending_choice == value and value in levels, "Wrong choice")
            known.add(value)
            answered.add(value)
            pending_choice = None
        elif kind == "route":
            require(value in {"direct", "export", "both", "revise"}, "Unknown route")
            route = value
            planned = approved = False
        elif kind == "plan":
            require(mode in {"lite", "pro"} and route != "revise", "Not ready for a plan")
            if mode == "pro":
                require(len(answered) >= 5, "Fewer than five answers")
                require(set(levels) <= known, "Unresolved delivery level")
            planned = True
            approved = False
        elif kind == "confirm":
            require(planned, "Confirmation before plan")
            approved = True
        elif kind == "ack":
            continue
        elif kind == "change":
            planned = approved = audited = executed = exported = False
            risky = True
            declined = False
        elif kind in {"run", "export"}:
            require(not delivered, "Already delivered")
            require(not (mode == "pro" or risky or planned) or approved, "Missing current approval")
            require(route != "revise", "Optimization pending")
            if kind == "run":
                require(route != "export", "Export-only request executed")
                executed = True
            else:
                require(route in {"export", "both"}, "Unexpected prompt export")
                exported = True
            audited = False
        elif kind in {"check", "fail"}:
            require(executed or exported, "No work to check")
            audited = kind == "check"
        elif kind == "deliver":
            require(audited, "Missing or failed verification")
            require((route == "export" or executed) and (route == "direct" or exported),
                    "Missing requested deliverable")
            delivered = True
        elif kind == "memory-consent":
            memory_consent = True
        elif kind == "save":
            require(mode == "pro" and memory_consent, "No memory consent")
            memory_consent = False
        else:
            raise TraceViolation(f"Unknown event: {event}")
    if pending_upgrade:
        return "upgrade"
    if pending_choice:
        return "choice"
    if delivered:
        return "delivered"
    if planned and not approved:
        return "waiting"
    return "active"
