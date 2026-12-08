from behave import given, then, when

from main import add_item, count, is_full, remove_item


@given('the inventory has {quantity:d} "{item}" items')
def inventory_with_item(context, quantity, item):
    context.inventory = {item: quantity}
    context.removal_error = None


@when('the player tries to remove {quantity:d} "{item}" items')
def try_removing(context, quantity, item):
    try:
        remove_item(context.inventory, item, quantity)
    except ValueError as error:
        context.removal_error = error


@when('the player adds {quantity:d} "{item}" items')
def add_to_inventory(context, quantity, item):
    add_item(context.inventory, item, quantity)


@then("the removal is rejected")
def removal_rejected(context):
    assert str(context.removal_error) == "not enough items"


@then("the removal succeeds")
def removal_succeeded(context):
    assert context.removal_error is None


@then('the inventory contains {quantity:d} "{item}" items')
def check_quantity(context, quantity, item):
    assert count(context.inventory, item) == quantity


@then("the inventory is full at capacity {capacity:d}")
def check_capacity(context, capacity):
    assert is_full(context.inventory, capacity)
