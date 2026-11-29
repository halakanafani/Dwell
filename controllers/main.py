from odoo import http
from odoo.http import request

class DwellWebsite(http.Controller):

    @http.route('/', type='http', auth='public', website=True)
    def dwell_home(self, **kw):
        properties = request.env['dwell.property'].sudo().search([], limit=6) if 'dwell.property' in request.env else []
        return request.render('dwell_management.dwell_homepage', {
            'properties': properties
        })

    @http.route('/stays', type='http', auth='public', website=True)
    def dwell_stays(self, **kw):
        properties = request.env['dwell.property'].sudo().search([]) if 'dwell.property' in request.env else []
        return request.render('dwell_management.dwell_stays_page', {
            'properties': properties
        })

    @http.route('/my-trips', type='http', auth='user', website=True)
    def dwell_my_trips(self, **kw):
        user_partner = request.env.user.partner_id
        bookings = request.env['dwell.booking'].sudo().search([('partner_id', '=', user_partner.id)]) if 'dwell.booking' in request.env else []
        return request.render('dwell_management.dwell_my_trips_page', {
            'bookings': bookings
        })

    @http.route('/register-property', type='http', auth='public', website=True)
    def dwell_register_property(self, **kw):
        return request.render('dwell_management.dwell_register_property_page', {})