# LMS Website

A custom Odoo website module that provides web-based access to Learning Management System features.

## Features

### LMS Homepage
- Dedicated LMS homepage.
- Navigation to enrollment and scholarship pages.

### Enrollment Management
- View student enrollments.
- Create new enrollments through website forms.
- Select students and courses.
- Display enrollment information.

### Scholarship Management
- View scholarship records.
- Create scholarships through website forms.
- Select the related enrollment.
- Enter scholarship discount amounts.

### Billing Management
- Select multiple enrollments.
- Select all enrollments using a checkbox.
- Allow LMS managers to trigger invoice generation.
- Display the number of generated and skipped invoices.

## Odoo Concepts Used

- Odoo HTTP Controllers
- Website routes
- QWeb website templates
- Odoo ORM
- Form submission using POST
- CSRF token handling
- User authentication
- Group-based access checks
- Backend model integration
- JavaScript checkbox interaction

## Dependencies

- base
- website
- learning_management

## Technical Information

- Module name: `lms_web_page`
- Odoo version: 20.0
