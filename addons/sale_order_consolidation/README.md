# Sale Order Consolidation

A custom Odoo 20 module that helps users consolidate multiple draft sales quotations belonging to the same customer into one selected dominating quotation.

## Features

### Quotation Selection
- Select multiple quotations from the Sales Order list view.
- Access the Merge Quotations action from the list view header.
- Validate that at least two quotations are selected.
- Ensure all selected quotations belong to the same customer.
- Allow merging only draft quotations.

### Dominating Quotation Wizard
- Open a wizard after selecting quotations.
- Display the selected quotations in a read-only field.
- Choose one quotation as the dominating quotation.
- Provide Merge Quotations and Cancel actions.

### Quotation Line Consolidation
- Copy product lines from the other selected quotations into the dominating quotation.
- Combine quantities when the same product already exists.
- Preserve selected line information such as unit price, discount, and taxes when creating new lines.
- Open the updated dominating quotation after merging.

## Odoo Concepts Used

- Python and Odoo ORM
- Model inheritance
- Transient models and wizards
- Many2one and Many2many fields
- Recordsets and recordset operations
- Environment context and active_ids
- Odoo actions and window actions
- Command.create() for relational field operations
- Sales Order and Sales Order Line integration
- XML view inheritance and XPath
- Object buttons
- UserError and validation
- Access control using ir.model.access.csv

## Dependencies

- base
- sale

## Technical Information

- Module name: sale_order_consolidation
- Odoo version: 20.0