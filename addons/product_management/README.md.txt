# Product Management Software

A custom Odoo 20 module that enhances product management by introducing an automated average purchase cost calculation directly into the product form.

## ✨ Key Features

### Average Purchase Cost
- Automatically calculate the average purchase cost of products.
- Consider confirmed purchase orders.
- Calculate average cost using purchase subtotals and purchased quantities.
- Display the calculated average cost directly in the product form.
- Display zero when no qualifying purchase records exist.

## ⚙️ Technical Implementation

| Component | Implementation |
|---|---|
| ERP Framework | Odoo 20 |
| Programming Language | Python |
| ORM | Odoo ORM |
| User Interface | XML Views |
| Model Extension | `product.template` |
| Computation | Computed Fields |
| View Customization | XML Inheritance and XPath |

## 🧠 Odoo Concepts Demonstrated

- Model inheritance (`_inherit`)
- Computed fields
- ORM search operations
- Recordset filtering
- Recordset mapping
- Purchase Order Line integration
- XML form view inheritance
- XPath expressions

## 📦 Dependencies

- `base`
- `purchase`

## 🚀 Installation

1. Copy the `product_management` folder into your Odoo custom addons directory.
2. Ensure the required dependencies are installed.
3. Restart the Odoo server.
4. Activate Developer Mode.
5. Update the Apps List.
6. Search for **Product Management Software**.
7. Install the module.

## 📂 Module Structure

\`\`\`text
product_management/
├── models/
│   ├── __init__.py
│   └── product_template.py
├── views/
│   └── product_view.xml
├── __init__.py
├── __manifest__.py
└── README.md
\`\`\`

## ℹ️ Technical Information

- **Module Name:** `product_management`
- **Display Name:** Product Management Software
- **Version:** 20.0.0.0.0
- **Odoo Version:** 20.0

---

Developed as part of my Odoo development portfolio.
