# Food-Supply-Chain-Stock-Reconciliation
# Case Study: Food Supply Chain Stock Reconciliation

## 1. Problem Statement
Food supply chains involve receiving, distributing, and storing food items across several locations. Stock may be damaged or discrepancies may occur between expected and actual stock.

This Python program compares stock received, distributed, damaged, and remaining across multiple locations. It identifies stock discrepancies and calculates replenishment requirements.

## 2. Objectives
- Record stock information for multiple locations.
- Calculate expected remaining stock.
- Compare expected and actual remaining stock.
- Identify stock discrepancies.
- Calculate replenishment requirements.
- Display a stock reconciliation report.

## 3. Assumptions
- All quantities are entered as whole numbers.
- Stock quantities cannot be negative.
- Distributed stock plus damaged stock cannot exceed received stock.
- Each location has a target stock quantity.
- Replenishment is calculated based on actual remaining stock.
- A discrepancy is calculated as actual stock minus expected stock.

## 4. Algorithm
1. Start.
2. Read the number of locations.
3. For each location, enter:
   - Location name
   - Quantity received
   - Quantity distributed
   - Quantity damaged
   - Actual remaining stock
   - Target stock
4. Validate the entered quantities.
5. Calculate expected remaining stock.
6. Calculate the stock discrepancy.
7. Calculate replenishment required.
8. Store the results in a list.
9. Display the reconciliation report for all locations.
10. Calculate total replenishment required.
11. Stop.

## 5. Pseudocode

```text
START

INPUT number_of_locations
CREATE empty locations list

FOR each location
    INPUT name
    INPUT received
    INPUT distributed
    INPUT damaged
    INPUT actual_remaining
    INPUT target_stock

    IF any quantity is negative
        DISPLAY invalid input
        CONTINUE
    ENDIF

    IF distributed + damaged > received
        DISPLAY invalid stock details
        CONTINUE
    ENDIF

    expected = received - distributed - damaged
    discrepancy = actual_remaining - expected

    IF actual_remaining < target_stock
        replenishment = target_stock - actual_remaining
    ELSE
        replenishment = 0
    ENDIF

    STORE location details in list
ENDFOR

FOR each location in locations
    DISPLAY stock details
    DISPLAY discrepancy
    DISPLAY replenishment requirement
ENDFOR

CALCULATE total replenishment
DISPLAY total replenishment

STOP
```

## 6. Flowchart

```mermaid
flowchart TD
    A([Start]) --> B[/Enter number of locations/]
    B --> C[Initialize locations list]
    C --> D[/Enter location stock details/]
    D --> E{Quantities valid?}
    E -- No --> F[Display invalid input]
    F --> J{More locations?}
    E -- Yes --> G[Calculate expected stock]
    G --> H[Calculate discrepancy]
    H --> I[Calculate replenishment]
    I --> K[Store details in list]
    K --> J
    J -- Yes --> D
    J -- No --> L[Display stock reconciliation report]
    L --> M[Calculate total replenishment]
    M --> N[/Display total replenishment/]
    N --> O([Stop])
```

## 7. Python Source Code
Save the program as `main.py`.

The Python program is included in this folder and uses lists, loops, conditional statements, input statements, and arithmetic operations to perform stock reconciliation.

## 8. Test Cases

| Test | Location | Received | Distributed | Damaged | Actual Remaining | Target | Expected Discrepancy | Replenishment |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | Warehouse A | 100 | 60 | 5 | 34 | -1 | 16 |
| 2 | Store B | 80 | 50 | 2 | 30 | +2 | 10 |
| 3 | Store C | 50 | 20 | 0 | 30 | 0 | 0 |
| 4 | Store D | 40 | 25 | 3 | 5 | -7 | 15 |

## 9. Sample Output

```text
Enter number of locations: 2

--- Location 1 ---
Enter location name: Warehouse A
Quantity received: 100
Quantity distributed: 60
Quantity damaged: 5
Actual remaining stock: 34
Target stock required: 50

--- Location 2 ---
Enter location name: Store B
Quantity received: 80
Quantity distributed: 50
Quantity damaged: 2
Actual remaining stock: 30
Target stock required: 40

========== FOOD SUPPLY CHAIN STOCK RECONCILIATION REPORT ==========

Location: Warehouse A
Received Stock       : 100
Distributed Stock    : 60
Damaged Stock       : 5
Expected Remaining   : 35
Actual Remaining     : 34
Stock Discrepancy   : -1
Replenishment Need   : 16
Status: Stock discrepancy detected
Action: Replenishment required

Location: Store B
Received Stock       : 80
Distributed Stock    : 50
Damaged Stock       : 2
Expected Remaining   : 28
Actual Remaining    : 30
Stock Discrepancy   : 2
Replenishment Need   : 10
Status: Stock discrepancy detected
Action: Replenishment required

Total Replenishment Required: 26
Stock reconciliation completed.
```

## 10. Conclusion
The Food Supply Chain Stock Reconciliation program successfully calculates expected stock, identifies differences between expected and actual quantities, and determines the replenishment requirements for multiple locations. It helps improve stock tracking, reduce shortages, and support efficient food inventory management.
