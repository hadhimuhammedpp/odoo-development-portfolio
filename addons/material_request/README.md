# Material Request Management

A custom Odoo 20 module for managing internal material requests, approval stages, purchase requests, and internal stock transfers.

## Features

### Material Request Management
- Create and manage material requests.
- Generate unique request reference numbers using an Odoo sequence.
- Track request dates, requesting users, and companies.
- Add multiple material request lines.
- Track request status.

### Request Approval
- Submit material requests.
- Support a first-approval stage.
- Approve or reject material requests.
- Track approval status through the status bar.

### Purchase Order Creation
- Specify Purchase Order (PO) or Internal Transfer (IT) for each request line.
- Select vendors for purchase-related materials.
- Generate purchase orders from material request lines.
- Link generated purchase orders to the material request in the main approval workflow.

### Internal Transfers
- Specify source and destination stock locations.
- Create internal stock transfers for IT request lines.
- Link generated transfers to the material request in the main approval workflow.

### RFQ Wizard
- Open a wizard to select vendors.
- Create purchase orders for selected vendors.
- Process internal transfer request lines through the wizard.

### Smart Buttons
- View related purchase orders.
- View related internal transfers.
- Display counts of generated records.

### Access Management
- Define User, Manager, and Head groups.
- Configure model access rights for material requests and request lines.
- Restrict selected form buttons using user groups.

## Odoo Concepts Used

- Python and Odoo ORM
- Model inheritance
- Many2one, One2many, and Many2many relationships
- Computed fields
- Model create override
- Odoo sequences
- Transient models and wizards
- Recordsets and filtering
- Relational commands (`Command.create`)
- Window actions and domains
- Stock picking and internal transfers
- Purchase Order integration
- XML views, menus, and buttons
- Security groups and access rights
- Odoo chatter and activity mixins

## Dependencies

- base
- purchase

## Technical Information

- Module name: `material_request`
- Odoo version: 20.0

> **Note:** The module's approval buttons and wizard workflows have implementation limitations. Review and test the approval permissions, purchase order creation, internal transfer linking, and module dependencies before production use.