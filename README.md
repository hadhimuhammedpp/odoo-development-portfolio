# Odoo Development Portfolio

A collection of personal Odoo modules built to practise and demonstrate ERP customization and development.

> **Status:** Portfolio preparation / review in progress. Module functionality, installation, and compatibility should be tested before production use.

## Modules

| Technical module | Display name | Version | Dependencies |
|---|---|---|---|
| `Related_sale_orders` | related sale orders | 20.0.0.0.0 | base, account, sale |\n| `due_amount_warning` | Due Amount Warning | 20.0.0.0.0 | base, sale |\n| `estate` | estate | 20.0.1.1 | base |\n| `hour_limit` | hour limit | 20.0.0.0.0 | base, project |\n| `learning_management` | Learning Management Software | 20.0.0.0.0 | base, sale, mail, contacts, crm, account, base_automation |\n| `lms_web_page` | LMS Web Page | 20.0.0.0.0 | base, website, learning_management |\n| `mandatory_attachment` | mandatory_attachment_for_po | 20.0.0.0.0 | base, purchase |\n| `material_request` | material request | 20.0.0.0.0 | base, purchase |\n| `product_management` | Product Management Software | 20.0.0.0.0 | base, purchase |\n| `sale_order_consolidation` | Sale Order Consolidation | 20.0.0.0.0 | base, sale |\n| `sale_order_task_creation` | sale order task creation | 20.0.0.0.0 | base, sale, project |\n
## Repository structure

```text
.
├── addons/
│   ├── module_one/
│   ├── module_two/
│   └── ...
├── .gitignore
└── README.md
```

Each folder inside `addons/` is an individual Odoo add-on.

## Requirements

- Odoo version: check each module's manifest and dependencies.
- PostgreSQL version: use the version supported by your Odoo installation.
- Python dependencies: install any additional packages required by the individual modules.

## Installation

1. Clone this repository.
2. Add the required module folder(s) to an Odoo add-ons path.
3. Ensure the dependencies listed in each module's `__manifest__.py` are installed.
4. Restart the Odoo server.
5. Update the Apps list and install the required module.

Exact installation and configuration steps may vary by Odoo version and module dependencies.

## Notes

- These are personal learning and development projects.
- Review access rights, business logic, and configuration in a test database before use.
- Do not use in production without appropriate testing.
- Screenshots, detailed feature descriptions, and module-specific documentation will be added after functionality review.

## License

A repository-wide license has not yet been selected. Check the licensing of all included code and dependencies before making this repository public.
