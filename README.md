# College Canteen Order Queue

## Project Overview

The College Canteen Order Queue is a Python project that manages food orders in a college canteen. It uses a queue to process orders in the same order they arrive.

The project follows the **FIFO (First In, First Out)** principle. For example, if a student orders a sandwich before another student orders tea, the sandwich order is completed first.

## Problem Statement

A college canteen receives food orders from multiple students. The canteen needs a simple way to store these orders and complete them in arrival order.

This program accepts food orders from the user, adds them to a queue, completes the first order, and displays the remaining orders.

## Project Objectives

- Understand the working of the queue data structure.
- Apply the FIFO principle to a real-world problem.
- Accept and validate user input.
- Add food orders to the queue.
- Remove the first order when it is completed.
- Display the remaining orders.

## Features

- Accepts the number of food orders from the user.
- Rejects negative order counts and non-numeric input.
- Rejects empty food names and entries containing only digits.
- Stores food orders in arrival order.
- Completes the first order in the queue.
- Displays the remaining orders.
- Handles an empty queue without trying to remove an order.

## Technology Used

- **Programming language:** Python 3
- **Data structure:** Queue implemented using a Python list
- **Concept:** FIFO (First In, First Out)
- **Interface:** Command-line interface

## How the Queue Works

Suppose three students place the following orders:

| Arrival order | Food item |
|---|---|
| 1 | Sandwich |
| 2 | Tea |
| 3 | Burger |

The program completes the Sandwich order first. Tea and Burger remain in the queue.

- **Before completion:** Sandwich → Tea → Burger
- **Completed order:** Sandwich
- **After completion:** Tea → Burger

## Functions Used

| Function | Purpose |
|---|---|
| `read_order_count()` | Accepts and validates the number of orders. |
| `collect_orders(count)` | Collects food names and stores them in arrival order. |
| `complete_first_order(orders)` | Removes and displays the first order, if one exists. |
| `display_remaining_orders(orders)` | Displays the orders still in the queue. |
| `main()` | Runs the program in the correct sequence. |

The program uses `append()` to add an order and `pop(0)` to remove the first order.

## Project Structure

```text
College-Canteen-Order-Queue/
├── canteen.py
└── README.md
```

## Requirements

- Python 3
- A terminal or command prompt

No additional Python libraries are required.

## How to Run

1. Open the project folder.
2. Open a terminal or Command Prompt in that folder.
3. Run the command:

```bash
python canteen.py
```

4. Enter the number of orders.
5. Enter each food order when prompted.

## Sample Output

```text
College Canteen Order Queue
Enter number of orders: 3
Enter order 1: Sandwich
Enter order 2: Tea
Enter order 3: Burger
Queue: Sandwich, Tea, Burger
Completed order: Sandwich
Remaining orders: Tea, Burger
```

## Test Cases

| Test case | Input | Expected result |
|---|---|---|
| 1. Multiple orders | Sandwich, Tea, Burger | Completes Sandwich; Tea and Burger remain. |
| 2. Single order | Pizza | Completes Pizza; no orders remain. |
| 3. Zero orders | 0 | Displays “No order to complete” and “No remaining orders.” |
| 4. Invalid order count | −2 or `abc` | Asks the user to enter the count again. |
| 5. Invalid food name | Empty input or `123` | Displays “invalid food!” and asks again. |

## Advantages

- Simple to understand and use.
- Processes orders fairly in arrival order.
- Handles common input errors.
- Runs without external libraries.

## Limitations

- Orders are stored only while the program is running.
- The program completes only one order per run.
- It does not store prices, quantities, or payment details.

## Future Improvements

- Add an option to complete orders until the queue is empty.
- Store food prices and quantities.
- Save completed orders to a file.
- Create a graphical interface for canteen staff.

## Learning Outcomes

After completing this project, students can:

- Explain the FIFO principle.
- Implement a queue using a Python list.
- Use functions to organize a program.
- Validate user input and handle exceptions.
- Apply data structures to a real-world problem.
