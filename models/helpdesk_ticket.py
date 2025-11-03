from odoo import api, fields, models

class HelpdeskTicket(models.Model):
    _inherit = 'helpdesk.ticket'

    suggestion_count = fields.Integer(compute='_compute_suggestion_count')

    def _compute_suggestion_count(self):
        Sug = self.env['assist.suggestion']
        for t in self:
            t.suggestion_count = Sug.search_count([('ticket_id','=',t.id)])

    def action_generate_ai_suggestion(self):
        Suggest = self.env['assist.suggestion']
        for t in self:
            prompt = self.env['assist.prompt'].search([('active','=',True)], limit=1)
            Suggest.create({'ticket_id': t.id, 'prompt_id': prompt.id}).action_request_ai()
        return True
