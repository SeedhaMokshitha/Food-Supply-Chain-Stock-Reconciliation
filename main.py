# Food Supply Chain Stock Reconciliation

locations = []

n = int(input("Enter number of locations: "))

for i in range(n):
    print(f"\n--- Location {i + 1} ---")

    name = input("Enter location name: ")
    received = int(input("Quantity received: "))
    distributed = int(input("Quantity distributed: "))
    damaged = int(input("Quantity damaged: "))
    actual_remaining = int(input("Actual remaining stock: "))
    target_stock = int(input("Target stock required: "))

    # Validate inputs
    if received < 0 or distributed < 0 or damaged < 0:
        print("Invalid input! Quantities cannot be negative.")
        continue

    if distributed + damaged > received:
        print("Invalid input! Distributed and damaged stock exceed received stock.")
        continue

    # Calculate expected remaining stock
    expected_remaining = received - distributed - damaged

    # Calculate stock discrepancy
    discrepancy = actual_remaining - expected_remaining

    # Calculate replenishment requirement
    if actual_remaining < target_stock:
        replenishment = target_stock - actual_remaining
    else:
        replenishment = 0

    # Store details in a list
    location = [
        name,
        received,
        distributed,
        damaged,
        expected_remaining,
        actual_remaining,
        discrepancy,
        replenishment
    ]

    locations.append(location)

# Display final report
print("\n========== FOOD STOCK RECONCILIATION REPORT ==========")

for location in locations:
    print(f"\nLocation: {location[0]}")
    print(f"Received Stock       : {location[1]}")
    print(f"Distributed Stock   : {location[2]}")
    print(f"Damaged Stock      : {location[3]}")
    print(f"Expected Remaining : {location[4]}")
    print(f"Actual Remaining  : {location[5]}")
    print(f"Stock Discrepancy : {location[6]}")
    print(f"Replenishment Need : {location[7]}")

    if location[6] == 0:
        print("Status: Stock matches expected quantity")
    else:
        print("Status: Stock discrepancy detected")

    if location[7] > 0:
        print("Action: Replenishment required")
    else:
        print("Action: Stock target achieved")

# Calculate total replenishment for all locations
total_replenishment = 0

for location in locations:
    total_replenishment += location[7]

print("\n===================================================")
print("Total Replenishment Required:", total_replenishment)
print("Stock reconciliation completed.")# Food Supply Chain Stock Reconciliation

locations = []

n = int(input("Enter number of locations: "))

for i in range(n):
    print(f"\n--- Location {i + 1} ---")

    name = input("Enter location name: ")
    received = int(input("Quantity received: "))
    distributed = int(input("Quantity distributed: "))
    damaged = int(input("Quantity damaged: "))
    actual_remaining = int(input("Actual remaining stock: "))
    target_stock = int(input("Target stock required: "))

    # Validate inputs
    if received < 0 or distributed < 0 or damaged < 0:
        print("Invalid input! Quantities cannot be negative.")
        continue

    if distributed + damaged > received:
        print("Invalid input! Distributed and damaged stock exceed received stock.")
        continue

    # Calculate expected remaining stock
    expected_remaining = received - distributed - damaged

    # Calculate stock discrepancy
    discrepancy = actual_remaining - expected_remaining

    # Calculate replenishment requirement
    if actual_remaining < target_stock:
        replenishment = target_stock - actual_remaining
    else:
        replenishment = 0

    # Store details in a list
    location = [
        name,
        received,
        distributed,
        damaged,
        expected_remaining,
        actual_remaining,
        discrepancy,
        replenishment
    ]

    locations.append(location)

# Display final report
print("\n========== FOOD STOCK RECONCILIATION REPORT ==========")

for location in locations:
    print(f"\nLocation: {location[0]}")
    print(f"Received Stock       : {location[1]}")
    print(f"Distributed Stock   : {location[2]}")
    print(f"Damaged Stock      : {location[3]}")
    print(f"Expected Remaining : {location[4]}")
    print(f"Actual Remaining  : {location[5]}")
    print(f"Stock Discrepancy : {location[6]}")
    print(f"Replenishment Need : {location[7]}")

    if location[6] == 0:
        print("Status: Stock matches expected quantity")
    else:
        print("Status: Stock discrepancy detected")

    if location[7] > 0:
        print("Action: Replenishment required")
    else:
        print("Action: Stock target achieved")

# Calculate total replenishment for all locations
total_replenishment = 0

for location in locations:
    total_replenishment += location[7]

print("\n===================================================")
print("Total Replenishment Required:", total_replenishment)
print("Stock reconciliation completed.")
