# Custom Contacts Module

## Overview
This module extends the Contacts model in Odoo to include a custom field called **Customer Code**.

## Features
- Adds a new field `customer_code` to the `res.partner` model
- Displays the field in the Contacts form view
- Positioned after the Tax ID (VAT) field using XML view inheritance

## Feature Demonstration

The module adds a **Customer Code** field to the Contacts form.

### Before
(No custom field present)
![Before](images/before.png)

### After
(Customer Code field added after Tax ID)
![After](images/after.png)

## Technical Approach
- Model extension using `_inherit`
- View modification using `inherit_id` and XPath

## Installation
1. Place module in custom addons directory
2. Update app list
3. Install module

## Author
Timothy Kibet Mutai