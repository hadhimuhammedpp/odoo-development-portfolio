# Customer Due Amount Warning & Credit Control

A custom Odoo 20 module that enhances customer credit management by introducing configurable warning and blocking thresholds, outstanding due monitoring, and automated email notifications in the Sales workflow.

## ✨ Key Features

### Customer Credit Configuration
- Enable or disable credit-limit monitoring for individual customers.
- Configure customer-specific warning thresholds.
- Configure blocking thresholds for Sales Orders.
- Support company-dependent credit configuration.

### Outstanding Due Monitoring
- Calculate total outstanding invoice amounts for customers.
- Compare outstanding dues against configured warning thresholds.
- Automatically generate warning messages when thresholds are exceeded.

### Sales Order Warning System
- Integrate credit warnings into the Sales Order form.
- Display highlighted warning banners.
- Show the customer's outstanding due amount.

### Blocking Threshold Validation
- Compare Sales Order totals against configured blocking amounts.
- Trigger the configured email notification when the blocking threshold is exceeded during confirmation.

### Automated Email Notification
- Use an Odoo email template for customer notifications.
- Include Sales Order details in the email.
- Include outstanding due information and the configured blocking amount.

## ⚙️ Technical Implementation

| Component | Implementation |
|---|---|
| ERP Framework | Odoo 20 |
| Programming Language | Python |
| ORM | Odoo ORM |
| UI Customization | XML Views |
| Email Integration | Odoo Mail Templates |
| Customer Model | `res.partner` |
| Sales Model | `sale.order` |
| Computation | Computed Fields |

## 🧠 Odoo Concepts Demonstrated

- Model inheritance (`_inherit`)
- Computed fields
- Dependency declarations using `@api.depends`
- ORM search and recordset operations
- Customer invoice integration
- Sales Order confirmation override
- Email template configuration
- Dynamic email content using QWeb
- XML form view inheritance
- XPath expressions
- Company-dependent fields
- External ID references

## 📦 Dependencies

- `base`
- `sale`

## 🚀 Installation

1. Copy the `due_amount_warning` folder into your Odoo custom addons directory.
2. Ensure the required dependencies are installed.
3. Restart the Odoo server.
4. Activate Developer Mode.
5. Update the Apps List.
6. Search for **Due Amount Warning**.
7. Install the module.

## 📂 Module Structure

\`\`\`text
due_amount_warning/
├── models/
│   ├── __init__.py
│   ├── res_partner.py
│   └── sale_order.py
├── views/
│   ├── res_partner_view.xml
│   └── sale_order_views.xml
├── data/
│   └── mail_template.xml
├── __init__.py
├── __manifest__.py
└── README.md
\`\`\`

## ℹ️ Technical Information

- **Module Name:** `due_amount_warning`
- **Display Name:** Due Amount Warning
- **Version:** 20.0.0.0.0
- **Odoo Version:** 20.0

---

Developed as part of my Odoo development portfolio.