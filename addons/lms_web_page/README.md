# LMS Website

A custom Odoo 20 website module that provides a web interface for managing student enrollments and scholarships through the Learning Management System.

## Features

### LMS Homepage
- Custom LMS homepage.
- Navigation to enrollment and scholarship pages.
- Website menu integration.

### Enrollment Management
- View student enrollments in a website table.
- Create enrollments using website forms.
- Select students and courses from dropdown lists.
- Submit enrollment details to the LMS backend.

### Scholarship Management
- View scholarship records.
- Create scholarships through website forms.
- Select an existing enrollment.
- Enter scholarship name and discount amount.
- View scholarship approval status.

### Bulk Invoice Generation
- Select multiple enrollments using checkboxes.
- Select All functionality using JavaScript.
- Manager-only invoice generation.
- Generate invoices for selected enrollments.
- Display the number of invoices generated and enrollments skipped.

### Security
- Login-required website routes.
- Manager group verification for billing.
- CSRF tokens in POST forms.
- Record access checking before invoice generation.

## Odoo Concepts Used

- Python and Odoo HTTP Controllers
- Website routes and request handling
- QWeb website templates
- Odoo ORM: search(), browse(), exists(), create()
- Model integration
- Website menu configuration
- GET and POST requests
- Form data processing
- User groups and access checking
- CSRF protection
- JavaScript DOM manipulation
- HTML forms and Bootstrap styling
- XML views and templates

## Dependencies

- base
- website
- learning_management

## Technical Information

- Module name: lms_web_page
- Odoo version: 20.0
