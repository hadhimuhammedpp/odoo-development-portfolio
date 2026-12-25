# Sale Order Consolidation

A custom Odoo module developed to consolidate multiple sales quotations into one selected quotation.

## Features

- Select multiple sales quotations.
- Choose a dominating quotation.
- Consolidate quotation lines into the selected quotation.
- Combine quantities of duplicate products.
- Remove duplicate product lines.
- Validate selected quotations before consolidation.
- Preserve the selected quotation as the main document.

## Odoo Concepts Used

- Python and Odoo ORM
- Sales Order model inheritance
- Many2one and One2many relationships
- Recordsets and loops
- Record creation and updates
- ORM methods such as `copy()`, `write()`, and `unlink()`
- Business validations
- Object buttons and server actions
- Form views and XML

## Dependencies

- base
- sale

## Technical Information

- Module name: `sale_order_consolidation`
- Odoo version: 20.0
