# Odoo Development Portfolio

### Odoo 20 | Python | ERP Customization | Business Workflow Automation

A collection of custom Odoo modules developed to explore, practise, and demonstrate ERP development, business process automation, and application customization.

This portfolio showcases practical implementations using Python, Odoo ORM, XML views, business logic, model inheritance, reporting, and workflow customization.

---

## About This Portfolio

This repository contains **11 custom Odoo modules**, covering different areas of ERP development.

The projects demonstrate:

- Custom Odoo model development and inheritance.
- Business logic and workflow automation.
- Relational fields and ORM operations.
- Computed fields and data validation.
- Wizards and server actions.
- Sales, Purchase, Accounting, and Project customizations.
- Website development using Odoo controllers and QWeb.
- PDF and Excel report generation.
- Access control and security configuration.

---

## Modules

| # | Module | Description | Dependencies |
|---|---|---|---|
| 01 | [Learning Management](addons/learning_management/) | Student enrollment, scholarships, batches, billing, and reports. | base, sale, mail, contacts, crm, account, base_automation |
| 02 | [LMS Web Page](addons/lms_web_page/) | Website integration for enrollment and scholarship management. | base, website, learning_management |
| 03 | [Material Request](addons/material_request/) | Material requests with purchase and internal transfer workflows. | base, purchase |
| 04 | [Sale Order Consolidation](addons/sale_order_consolidation/) | Consolidating quotation lines into a selected quotation. | base, sale |
| 05 | [Sale Order Task Creation](addons/sale_order_task_creation/) | Creating project tasks and subtasks from sales order lines. | base, sale, project |
| 06 | [Related Sale Orders](addons/Related_sale_orders/) | Linking eligible sales orders to customer invoices. | base, account, sale |
| 07 | [Due Amount Warning](addons/due_amount_warning/) | Customer outstanding amount warnings and sales order checks. | base, sale |
| 08 | [Mandatory Attachment](addons/mandatory_attachment/) | Purchase order attachment validation based on configuration. | base, purchase |
| 09 | [Product Management](addons/product_management/) | Computation of average product cost from confirmed purchase lines. | base, purchase |
| 10 | [Hour Limit](addons/hour_limit/) | Daily timesheet hour limit validation for project tasks. | base, project |
| 11 | [Estate](addons/estate/) | Estate module development and practice. | base |

---

## Technologies & Concepts

### Backend Development
- Python
- Odoo ORM
- Model Inheritance
- Computed Fields
- Constraints and Onchange Methods
- Recordsets and Relational Fields

### Odoo Framework
- XML Views
- Window Actions
- Server Actions
- Wizards
- QWeb Templates
- HTTP Controllers
- Security Groups and Access Control

### ERP Functional Areas
- Sales Management
- Purchase Management
- Inventory Operations
- Accounting Integration
- Project Management
- Student and Enrollment Management

### Reporting & Database
- PostgreSQL
- SQL Queries
- PDF Reports
- Excel Reports
- XlsxWriter

### Website Development
- HTML
- CSS
- JavaScript
- Bootstrap
- Odoo Website Framework

---

## Repository Structure

```text
odoo-development-portfolio/
│
├── addons/
│   ├── Related_sale_orders/
│   ├── due_amount_warning/
│   ├── estate/
│   ├── hour_limit/
│   ├── learning_management/
│   ├── lms_web_page/
│   ├── mandatory_attachment/
│   ├── material_request/
│   ├── product_management/
│   ├── sale_order_consolidation/
│   └── sale_order_task_creation/
│
├── .gitignore
├── LICENSE
└── README.md

```

---

## Installation

1. Download this repository.
2. Copy the required module from the `addons` folder.
3. Add it to your Odoo add-ons directory.
4. Restart the Odoo server.
5. Open Odoo Apps, update the Apps List, and install the module.

**Odoo Version:** 20

---

## License

This project is licensed under the [MIT License](LICENSE).

---

## Connect

**GitHub:** [hadhimuhammedpp](https://github.com/hadhimuhammedpp)

*Built with Python and Odoo.*
