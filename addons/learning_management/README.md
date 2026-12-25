# Learning Management System (LMS)

A custom Odoo module developed to manage student enrollments, courses, scholarships, batches, and billing operations.

## Features

### Student Management
- Maintain student information.
- Store student reference IDs.
- Link student records with enrollments.

### Course and Enrollment Management
- Manage course enrollments.
- Track enrollment status.
- Validate enrollment information.
- Manage enrollment fees and due dates.

### Scholarship Management
- Create scholarships for enrollments.
- Manage scholarship approval stages.
- Validate discount amounts.
- Track scholarship status.

### Batch Management
- Group enrollments into batches.
- Configure batch capacity and course.
- Track student counts and revenue.

### Billing and Invoicing
- Generate invoices for enrollments.
- Manage batch billing.
- Track invoicing status.
- Support scheduled invoice generation.

### Reports
- Generate LMS PDF reports.
- Generate scholarship PDF reports.
- Export LMS and scholarship data to Excel.

## Odoo Concepts Used

- Python and Odoo ORM
- Model relationships
- Computed fields and onchange methods
- Constraints and validations
- Wizards
- Scheduled actions (Cron)
- QWeb PDF reports
- Excel reports
- Access rights and security groups
- Email templates

## Dependencies

- base
- sale
- mail
- contacts
- crm
- account
- base_automation

## Technical Information

- Module name: `learning_management`
- Odoo version: 20.0
