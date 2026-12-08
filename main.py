def _require_positive_quantity(qty: int) -> None:
    if qty <= 0:
        raise ValueError("quantity must be positive")


def add_item(inv: dict[str, int], item: str, qty: int = 1) -> None:
    _require_positive_quantity(qty)
    inv[item] = count(inv, item) + qty


def remove_item(inv: dict[str, int], item: str, qty: int = 1) -> None:
    _require_positive_quantity(qty)
    remaining = count(inv, item) - qty
    if remaining < 0:
        raise ValueError("not enough items")
    if remaining == 0:
        del inv[item]
    else:
        inv[item] = remaining


def count(inv: dict[str, int], item: str) -> int:
    return inv.get(item, 0)


def is_full(inv: dict[str, int], capacity: int) -> bool:
    return sum(inv.values()) >= capacity
