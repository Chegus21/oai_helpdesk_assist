# -*- coding: utf-8 -*-
{
  'name': 'Helpdesk AI Assist',
  'summary': 'Asistente de IA para Helpdesk con dashboard OWL y automatizaciones',
  'version': '19.0.1.0.0',
  'category': 'Helpdesk',
  'author': 'Tu Nombre',
  'license': 'LGPL-3',
  'depends': ['base', 'helpdesk', 'mail', 'web'],
  'data': [
    'security/security.xml',
    'security/ir.model.access.csv',
    'views/menu.xml',
    'views/assist_prompt_views.xml',
    'views/assist_suggestion_views.xml',
    'views/helpdesk_views.xml',
    'data/mail_templates.xml',
    'data/ir_cron.xml',
  ],
  'assets': {
    'web.assets_backend': [
      'oai_helpdesk_assist/static/src/js/dashboard.js',
      'oai_helpdesk_assist/static/src/xml/dashboard.xml',
    ],
  },
  'application': False,
  'installable': True,
}
