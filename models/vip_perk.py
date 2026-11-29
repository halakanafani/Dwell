from odoo import models, fields


class DwellVipPerk(models.Model):
    _name = 'dwell.vip.perk'
    _description = 'VIP Perk'
    _order = 'id'

    name = fields.Char(string='Perk', required=True)