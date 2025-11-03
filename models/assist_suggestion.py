from odoo import api, fields, models, _
from odoo.exceptions import UserError

class AssistSuggestion(models.Model):
    _name = 'assist.suggestion'
    _description = 'AI Suggestion'
    _order = 'create_date desc'
    name = fields.Char()
    ticket_id = fields.Many2one('helpdesk.ticket', required=True, index=True)
    prompt_id = fields.Many2one('assist.prompt')
    request_payload = fields.Text()
    response_text = fields.Text()
    score = fields.Float()
    state = fields.Selection([('draft','Draft'),('pending','Pending'),('done','Done'),('error','Error')], default='draft')
    error_message = fields.Text()

    def action_request_ai(self):
        for rec in self:
            rec.state = 'pending'
            rec._process_ai_call()

    def _process_ai_call(self):
        for rec in self:
            try:
                text = (rec.prompt_id.template or 'Sugerir respuesta') + ': ' + (rec.ticket_id.description or '')
                rec.write({
                    'response_text': text[:4000],
                    'state': 'done',
                    'name': _('Sugerencia para %s') % rec.ticket_id.name
                })
            except Exception as e:
                rec.write({'state': 'error', 'error_message': str(e)})
