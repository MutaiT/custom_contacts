from odoo import models,fields

class ResPartner(models.Model):
    _inherit = 'res.partner'

    # Custome field to store a unique customer reference code
    customer_code = fields.Char(string="Customer Code")