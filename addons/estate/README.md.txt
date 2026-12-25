# Estate Management – Odoo 20

A custom Odoo 20 module for managing real estate properties, customer offers, property categories, and property-related business operations.

## Overview

The Estate Management module provides a structured way to manage property listings and customer offers within Odoo.

It includes property management, offer processing, property categorization, pricing calculations, and configurable property tags.

## Features

### 1. Property Management
- Create and manage property records.
- Maintain property names, addresses, descriptions, and postal codes.
- Store bedrooms, bathrooms, living area, garden area, and garage information.
- Assign salespeople and buyers.
- Manage property availability and status.

### 2. Property Offers
- Create customer offers for properties.
- Record offer prices and customers.
- Accept or reject offers.
- Automatically update the property's selling price and buyer when an offer is accepted.
- Calculate offer deadlines based on configurable validity periods.
- Validate that offer prices are positive.

### 3. Property Types
- Create and manage property categories.
- Organize properties by type.
- Display the number of offers associated with each property type.
- View related properties and their details.

### 4. Property Tags
- Create reusable property tags.
- Assign colors to tags.
- Prevent duplicate tag names.
- Organize property records using tags.

### 5. Price and Area Calculations
- Calculate total property area using living area and garden area.
- Calculate the best offer price from available offers.
- Maintain expected and selling prices.
- Validate selling prices against configured business rules.

### 6. Business Operations
- Mark properties as sold.
- Cancel property listings.
- Prevent invalid selling and cancellation operations.
- Restrict property deletion based on its status.
- Automatically populate garden details when the garden option is enabled.

## Odoo Concepts Demonstrated

- Custom model creation
- Python and Odoo ORM
- Many2one, One2many, and Many2many relationships
- Computed fields using `@api.depends`
- Onchange methods
- Computed fields with inverse methods
- Model constraints
- SQL constraints
- Recordset operations
- Business logic and validation
- Object methods and buttons
- XML list, form, and search views
- Window actions and menu items
- Statusbar widgets
- Search filters and grouping
- Color picker and tag widgets

## Module Structure

```text
estate/
├── __init__.py
├── __manifest__.py
├── models/
│   ├── __init__.py
│   └── property model files
├── security/
│   └── ir.access.csv
├── views/
│   ├── new_menu.xml
│   ├── offers.xml
│   ├── second_menu.xml
│   ├── property_tags.xml
│   └── estate_menus.xml
└── README.md
```

## Dependencies

- `base`

## Technical Information

| Information | Details |
|---|---|
| Module Name | `estate` |
| Odoo Version | 20.0 |
| Version | 20.0.1.1 |
| License | LGPL-3 |
| Category | Education |

## Installation

1. Copy the `estate` module into your custom Odoo add-ons directory.
2. Restart the Odoo server.
3. Update the Apps list.
4. Search for Estate.
5. Install the module.

## License

This module is distributed under the LGPL-3 license, as specified in its manifest.
