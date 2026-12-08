Feature: Manage a player's inventory
  Scenario: Reject an attempt to remove more items than available
    Given the inventory has 2 "potion" items
    When the player tries to remove 3 "potion" items
    Then the removal is rejected
    And the inventory contains 2 "potion" items

  Scenario: Reach the capacity with two kinds of items
    Given the inventory has 2 "potion" items
    When the player adds 1 "key" items
    Then the inventory is full at capacity 3

  Scenario: Remove the last item from a stack
    Given the inventory has 1 "key" items
    When the player tries to remove 1 "key" items
    Then the removal succeeds
    And the inventory contains 0 "key" items
