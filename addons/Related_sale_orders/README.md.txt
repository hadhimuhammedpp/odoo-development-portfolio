# Related Sales Orders in Customer Invoices

A custom Odoo 20 module that connects multiple Sales Orders with a Customer Invoice and simplifies invoice line creation through automatic Sales Order line population.

## ✨ Key Features

### Related Sales Order Selection
- Add a Related Sales Orders field to the Customer Invoice form.
- Select multiple Sales Orders for a single invoice.
- Display selected Sales Orders using a Many2many Tags widget.
- Filter Sales Orders based on the invoice customer.
- Display orders with a To Invoice status.
- Make the field read-only after invoice posting.

### Automatic Invoice Line Population
- Trigger invoice line population when related Sales Orders are selected.
- Retrieve order lines from the selected Sales Orders.
- Populate invoice lines with corresponding products.
- Transfer product quantities and unit prices.

### Invoice Posting Integration
- Extend the standard invoice posting workflow.
- Process related Sales Orders during invoice posting.
- Update eligible Sales Order invoice statuses.

## ⚙️ Technical Implementation

| Component | Implementation |
|---|---|
| ERP Framework | Odoo 20 |
| Programming Language | Python |
| ORM | Odoo ORM |
| Extended Model | `account.move` |
| Related Model | `sale.order` |
| UI Customization | XML Views |
| Integration | Sales and Accounting |

## 🧠 Odoo Concepts Demonstrated

- Model inheritance (`_inherit`)
- Many2many relational fields
- Onchange methods (`@api.onchange`)
- ORM recordset operations
- Relational commands (`Command.create`)
- Method overriding
- Invoice posting workflow
- Domain filtering
- Sales Order and Customer Invoice integration
- XML view inheritance
- XPath expressions
- Many2many Tags widget

## 📦 Dependencies

- `base`
- `account`
- `sale`

## 🚀 Installation

1. Copy the `Related_sale_orders` folder into your Odoo custom addons directory.
2. Ensure the required dependencies are installed.
3. Restart the Odoo server.
4. Activate Developer Mode.
5. Update the Apps List.
6. Search for **related sale orders**.
7. Install the module.

## 📂 Module Structure

\`\`\`text
Related_sale_orders/
├── models/
│   ├── __init__.py
│   └── related_sale_orders.py
├── views/
│   └── invoice_view.xml
├── __init__.py
├── __manifest__.py
└── README.md
\`\`\`

## ℹ️ Technical Information

- **Module Name:** `Related_sale_orders`
- **Display Name:** related sale orders
- **Version:** 20.0.0.0.0
- **Odoo Version:** 20.0

---

Developed as part of my Odoo development portfolio.