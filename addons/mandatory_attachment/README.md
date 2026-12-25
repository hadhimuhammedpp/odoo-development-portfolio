# Mandatory Attachment for Purchase Orders

A custom Odoo module developed to enforce attachment requirements in the Purchase workflow.

## Features

- Enforce mandatory document attachments for purchase orders.
- Validate attachment availability before proceeding with the configured purchase operation.
- Prevent users from completing the restricted operation when required attachments are missing.

## Odoo Concepts Used

- Python and Odoo ORM
- Model inheritance
- Purchase Order customization
- Business validations
- UserError and ValidationError
- Object methods
- XML views
- Odoo attachment handling

## Dependencies

- base
- purchase

## Technical Information

- Module name: `mandatory_attachment`
- Odoo version: 20.0
