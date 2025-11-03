from odoo.tests.common import TransactionCase

class TestAssist(TransactionCase):

    def setUp(self):
        super().setUp()
        self.Ticket = self.env['helpdesk.ticket']
        self.Prompt = self.env['assist.prompt']
        self.Suggestion = self.env['assist.suggestion']
        self.prompt = self.Prompt.create({'name': 'Std', 'template': 'Genera una respuesta clara.'})

    def test_generate_suggestion(self):
        t = self.Ticket.create({'name': 'Prueba', 'description': 'Cliente pregunta por estado.'})
        t.action_generate_ai_suggestion()
        sug = self.Suggestion.search([('ticket_id','=',t.id)], limit=1)
        self.assertTrue(sug and sug.state == 'done')
