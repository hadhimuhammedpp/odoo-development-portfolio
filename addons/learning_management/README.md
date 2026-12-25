# Learning Management System (LMS)

A custom Odoo 20 module developed to manage students, courses, enrollments, scholarships, batches, and billing operations for an educational institution.

## Features

### Student Management
- Maintain student details and reference IDs.
- Validate student reference IDs.
- Track student enrollments.

### Course and Enrollment Management
- Manage courses using Odoo products.
- Create and track student enrollments.
- Manage enrollment statuses and due dates.
- Validate course fees and enrollment dates.

### Scholarship Management
- Apply scholarships to student enrollments.
- Manage multi-stage scholarship approvals.
- Calculate approved scholarship discounts.
- Apply approved discounts during invoice generation.

### Batch Management
- Group enrollments into batches.
- Configure batch capacity and courses.
- Track student counts and batch revenue.
- Validate batch capacity and course assignments.

### Billing and Invoicing
- Generate customer invoices for eligible enrollments.
- Track invoice payment status.
- Generate invoices automatically through scheduled actions.
- Support batch billing operations.

### Reports
- Generate LMS PDF reports.
- Generate scholarship PDF reports.
- Export LMS and scholarship reports to Excel.

### Access and Communication
- Configure user access groups.
- Use Odoo chatter and activity features.
- Use email templates and scheduled actions.

## Odoo Concepts Used

- Python and Odoo ORM
- Model inheritance
- Many2one, One2many, and Many2many relationships
- Computed fields and onchange methods
- Constraints and validations
- Wizards and transient models
- Scheduled actions (Cron)
- QWeb PDF reports
- Excel report generation using XlsxWriter
- SQL queries
- Access rights and security groups
- Email templates and server actions
- Odoo views, menus, and actions

## Dependencies

- base
- sale
- mail
- contacts
- crm
- account
- base_automation

## Technical Information

- Module name: learning_management
- Odoo version: 20.0