# Material Request Management

A custom Odoo module developed to manage material requests, approval workflows, and procurement operations.

## Features

- Create material requests.
- Add multiple products to a material request.
- Support purchase and internal transfer operations.
- Generate separate RFQs for different vendors.
- Consolidate multiple product lines for the same vendor into one RFQ.
- Support multi-level approval workflows.
- Route requests through department manager and department head approvals.
- Track material request status.

## Odoo Concepts Used

- Python and Odoo ORM
- Model inheritance
- Many2one and One2many relationships
- Recordsets and loops
- Purchase Order and Stock Picking integration
- Approval workflows and state transitions
- Business validations
- ORM methods
- XML views and buttons
- Access rights

## Dependencies

- base
- purchase

## Technical Information

- Module name: `material_request`
- Odoo version: 20.0
