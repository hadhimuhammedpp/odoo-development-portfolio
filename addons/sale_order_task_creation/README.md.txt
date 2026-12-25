# Sale Order Task Creation

An Odoo 20 custom module that connects Sales Orders with Project Management by creating project tasks and subtasks from sales order lines.

## Overview

This module extends the Sales Order workflow to support project-based task creation. Users can select a customer-related project on a Sales Order and generate a project task containing information derived from the order and its products.

## Features

- **Project Selection:** Select a project directly from a Sales Order.
- **Customer-Based Filtering:** Display projects associated with the selected customer.
- **Task Generation:** Create a project task using the Sales Order number and customer name.
- **Automatic Subtask Creation:** Generate subtasks from individual sales order products.
- **Repeated Product Handling:** Organize repeated products under a parent task with corresponding subtasks.
- **Quantity-Based Task Names:** Include product quantities in applicable task names.
- **Project Navigation:** Open the associated project after task creation.
- **Sales Order Integration:** Add a Create Tasks button to the Sales Order form.

## Technical Concepts

This module demonstrates practical Odoo development concepts:

- Model inheritance using `_inherit`
- Many2one relational fields
- Boolean fields
- ORM record creation
- One2many commands using `Command.create()`
- Recordset iteration and sorting
- Dictionary-based data grouping
- XML form view inheritance
- XPath expressions
- Object buttons and window actions
- Domain filtering

## Module Structure

```text
sale_order_task_creation/
├── __init__.py
├── __manifest__.py
├── models/
│   ├── __init__.py
│   └── sale_order.py
├── views/
│   └── sale_order_view.xml
└── README.md