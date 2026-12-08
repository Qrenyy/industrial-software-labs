# main.py
from typing import Dict, List, Tuple


def add_activity(log: Dict[str, int], name: str, minutes: int) -> None:
    if minutes < 0:
        raise ValueError("minutes must be >= 0")
    log[name] = log.get(name, 0) + minutes


def total_minutes(log: Dict[str, int]) -> int:
    return sum(log.values())


def top_activity(log: Dict[str, int]) -> Tuple[str, int]:
    if not log:
        raise ValueError("empty log")
    return max(log.items(), key=lambda x: x[1])


def shares_percent(log: Dict[str, int]) -> Dict[str, float]:
    total = total_minutes(log)
    if total == 0:
        return {k: 0.0 for k in log}
    return {k: 100.0 * v / total for k, v in log.items()}


def activities_sorted(log: Dict[str, int]) -> List[Tuple[str, int]]:
    return sorted(log.items(), key=lambda x: (-x[1], x[0]))
