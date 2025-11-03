# -*- coding: utf-8 -*-
from odoo import http
from odoo.http import request

class HelpdeskAIController(http.Controller):
    @http.route('/oai_helpdesk_assist/kpis', type='json', auth='user')
    def kpis(self):
        Ticket = request.env['helpdesk.ticket'].sudo()
        return {
            'open': Ticket.search_count([('stage_id.is_closed','=',False)]),
            'in_progress': Ticket.search_count([('stage_id.name','=','In Progress')]),
            'stuck': Ticket.search_count([('priority','=','3')]),
        }

    @http.route('/oai_helpdesk_assist/tickets', type='json', auth='user')
    def tickets(self):
        recs = request.env['helpdesk.ticket'].sudo().search([], limit=50)
        return [{'id': r.id, 'name': r.name, 'stage_name': r.stage_id.name} for r in recs]

    @http.route('/oai_helpdesk_assist/suggestions', type='json', auth='user')
    def suggestions(self, ticket_id):
        Sug = request.env['assist.suggestion'].sudo().search([('ticket_id','=',ticket_id)], order='create_date desc', limit=10)
        return [{'id': s.id, 'response_text': s.response_text or ''} for s in Sug]

    @http.route('/oai_helpdesk_assist/generate', type='json', auth='user')
    def generate(self, ticket_id):
        t = request.env['helpdesk.ticket'].browse(int(ticket_id)).sudo()
        t.action_generate_ai_suggestion()
        return {'ok': True}
