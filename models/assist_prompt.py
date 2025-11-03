from odoo import api, fields, models

class AssistPrompt(models.Model):
    _name = 'assist.prompt'
    _description = 'AI Prompt'
    name = fields.Char(required=True)
    provider = fields.Selection([('openai','OpenAI'),('azure','Azure'),('custom','Custom')], default='custom', required=True)
    template = fields.Text(required=True)
    active = fields.Boolean(default=True)
