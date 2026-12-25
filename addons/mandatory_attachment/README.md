# Mandatory Purchase Order Attachments

A custom Odoo 20 module that introduces configurable attachment requirements for Purchase Orders, helping organizations enforce document submission during the purchasing process.

## ✨ Key Features

### Purchase Configuration
- Add a Require Attachment setting to Purchase configuration.
- Enable or disable mandatory attachment validation.
- Configure the requirement at company level.
- Integrate the setting into Odoo Purchase Settings.

### Purchase Order Validation
- Validate attachments during Purchase Order confirmation.
- Apply attachment validation when the order total exceeds 1,000.
- Prevent confirmation when the required attachment is missing.
- Display validation errors to users.

### Supported Attachment Formats
- PDF (`application/pdf`)
- PNG (`image/png`)
- JPEG (`image/jpeg`)

### Company-Level Configuration
- Extend the company model with an attachment requirement setting.
- Expose the company setting through Odoo General Settings.
- Use the configured company setting during Purchase Order validation.

## ⚙️ Technical Implementation

| Component | Implementation |
|---|---|
| ERP Framework | Odoo 20 |
| Programming Language | Python |
| ORM | Odoo ORM |
| Configuration | Purchase Settings |
| Extended Models | `purchase.order`, `res.company`, `res.config.settings` |
| Attachment Model | `ir.attachment` |
| UI Customization | XML Views |

## 🧠 Odoo Concepts Demonstrated

- Model inheritance (`_inherit`)
- Related fields
- Computed fields
- Method overriding
- Purchase Order workflow customization
- Attachment management using `ir.attachment`
- MIME type validation
- Company-level configuration
- Transient models
- XML view inheritance
- XPath expressions
- UserError exception handling

## 📦 Dependencies

- `base`
- `purchase`

## 🚀 Installation

1. Copy the `mandatory_attachment` folder into your Odoo custom addons directory.
2. Ensure the required dependencies are installed.
3. Restart the Odoo server.
4. Activate Developer Mode.
5. Update the Apps List.
6. Search for **mandatory_attachment_for_po**.
7. Install the module.
8. Configure the attachment requirement in Purchase Settings.

## 📂 Module Structure

\`\`\`text
mandatory_attachment/
├── models/
│   ├── __init__.py
│   ├── purchase_order.py
│   ├── res_company.py
│   └── res_config_settings.py
├── views/
│   └── config_settings_views.xml
├── __init__.py
├── __manifest__.py
└── README.md
\`\`\`

## ℹ️ Technical Information

- **Module Name:** `mandatory_attachment`
- **Display Name:** mandatory_attachment_for_po
- **Version:** 20.0.0.0.0
- **Odoo Version:** 20.0

---

Developed as part of my Odoo development portfolio.