RULES = (
    ("first-lab", "Первая лабораторная", "lab_submitted", 1),
    ("lab-regular", "Пять лабораторных", "lab_submitted", 5),
    ("review-helper", "Помощник по ревью", "review_helped", 3),
)


def earned_badges(events):
    """Award each rule once for distinct (event type, event ID) pairs."""
    by_kind = {kind: set() for _, _, kind, _ in RULES}
    for event in events:
        kind, event_id = event["kind"], event["id"]
        if kind in by_kind:
            by_kind[kind].add(event_id)
    return [
        {"code": code, "title": title}
        for code, title, kind, threshold in RULES
        if len(by_kind[kind]) >= threshold
    ]
