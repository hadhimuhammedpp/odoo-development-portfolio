# Project Task Daily Hour Limit

A custom Odoo 20 module that introduces configurable daily timesheet hour limits for Project Tasks, helping organizations monitor and control employee time entries.

## ✨ Key Features

### Daily Hour Configuration
- Configure a daily hour limit directly on a Project Task.
- Add an Hours Per Day field to the task form.
- Maintain task-specific daily hour limits.

### Timesheet Monitoring
- Monitor employee timesheet entries associated with a task.
- Calculate total recorded hours for an employee on a particular date.
- Consider task, employee, and date when checking recorded hours.

### Daily Hour Validation
- Automatically validate timesheet entries.
- Compare recorded hours against the configured daily limit.
- Raise a validation error when the daily limit is exceeded.

## ⚙️ Technical Implementation

| Component | Implementation |
|---|---|
| ERP Framework | Odoo 20 |
| Programming Language | Python |
| ORM | Odoo ORM |
| UI Customization | XML Views |
| Extended Model | `project.task` |
| Validation | ORM Constraints |
| Integration | Project Timesheets |

## 🧠 Odoo Concepts Demonstrated

- Model inheritance (`_inherit`)
- Integer fields
- ORM constraints (`@api.constrains`)
- Timesheet integration
- Recordset filtering
- Recordset mapping
- Python aggregation using `sum()`
- Exception handling using `UserError`
- XML form view inheritance
- XPath expressions

## 📦 Dependencies

- `base`
- `project`

## 🚀 Installation

1. Copy the `hour_limit` folder into your Odoo custom addons directory.
2. Ensure the required dependencies are installed.
3. Restart the Odoo server.
4. Activate Developer Mode.
5. Update the Apps List.
6. Search for **hour limit**.
7. Install the module.

## 📂 Module Structure

\`\`\`text
hour_limit/
├── models/
│   ├── __init__.py
│   └── project_task.py
├── views/
│   └── task_view.xml
├── __init__.py
├── __manifest__.py
└── README.md
\`\`\`

## ℹ️ Technical Information

- **Module Name:** `hour_limit`
- **Display Name:** hour limit
- **Version:** 20.0.0.0.0
- **Odoo Version:** 20.0

---

Developed as part of my Odoo development portfolio.
