# 🤖 OAI Helpdesk Assist  
**Módulo para Odoo 19 que integra asistencia inteligente en tickets de Helpdesk**  
> Incluye backend, vistas, OWL, controladores, datos, seguridad y pruebas automáticas.  
> Listo para instalar con `-i oai_helpdesk_assist`.

---

## ✨ Características principales

- 🧠 **Asistente inteligente** integrado en Helpdesk con generación de sugerencias automáticas.  
- 💬 **Prompts configurables** por usuario o grupo, con historial de ejecución.  
- ⚙️ **Automatizaciones** mediante *cron jobs* y plantillas de correo (`mail.template`).  
- 🪶 **Interfaz OWL moderna** para dashboard y panel lateral de sugerencias.  
- 🔐 **Seguridad avanzada**: grupos, ACL y restricciones por modelo.  
- 🧩 **Backend modular** (modelos, controladores y datos), preparado para pruebas y extensión.  

---

## 📦 Instalación

### 1️⃣ Clonar o copiar el módulo
Coloca la carpeta `oai_helpdesk_assist/` dentro de tu carpeta de módulos personalizados:

odoo/custom_addons/oai_helpdesk_assist/

bash
Copy code

### 2️⃣ Instalar dependencias y entorno
```bash
python -m venv .venv
source .venv/bin/activate      # macOS/Linux
# .venv\Scripts\activate       # Windows

pip install -r odoo/requirements.txt
3️⃣ Crear base de datos y ejecutar Odoo
bash
Copy code
python odoo/odoo-bin -c odoo.conf -d oai_dev -i oai_helpdesk_assist --dev=reload,qweb,assets
👉 Luego abre http://localhost:8069

🧱 Estructura del módulo
pgsql
Copy code
oai_helpdesk_assist/
├── __init__.py
├── __manifest__.py
├── README.md
├── security/
│   ├── ir.model.access.csv
│   └── security.xml
├── models/
│   ├── __init__.py
│   ├── assist_prompt.py
│   ├── assist_suggestion.py
│   └── helpdesk_ticket.py
├── controllers/
│   ├── __init__.py
│   └── main.py
├── views/
│   ├── menu.xml
│   ├── assist_prompt_views.xml
│   ├── assist_suggestion_views.xml
│   ├── helpdesk_views.xml
│   └── assets.xml
├── data/
│   ├── ir_cron.xml
│   └── mail_templates.xml
├── static/
│   ├── description/
│   │   └── icon.png
│   ├── src/
│   │   ├── js/dashboard.js
│   │   └── xml/dashboard.xml
│   └── images/
│       └── thumbnail.png
├── tests/
│   └── test_assist.py
└── __init__.py
🧩 Modelos principales
Modelo	Archivo	Descripción
assist.prompt	assist_prompt.py	Define prompts base para generar sugerencias.
assist.suggestion	assist_suggestion.py	Almacena respuestas o sugerencias generadas.
helpdesk.ticket	helpdesk_ticket.py	Extiende el modelo nativo con campos de asistencia.

🕹️ Controladores
Archivo: controllers/main.py
Provee endpoints para comunicación OWL y APIs REST (por ejemplo, /assist/suggest).
Permite que el dashboard OWL actualice sugerencias en tiempo real.

🪶 OWL Frontend (src/)
El módulo incluye componentes OWL modernos para enriquecer la experiencia del usuario en Helpdesk:

Archivo	Descripción
src/js/dashboard.js	Lógica OWL para renderizar sugerencias y métricas.
src/xml/dashboard.xml	Vista declarativa del dashboard en QWeb/OWL.
views/assets.xml	Registra scripts y estilos en el bundle de Odoo.

🧩 Compatible con el nuevo sistema de web assets de Odoo 19.

🛡️ Seguridad
Archivo	Rol
security/ir.model.access.csv	Define permisos CRUD para modelos personalizados.
security/security.xml	Define grupos (assist_user, assist_manager) y reglas.

⏱️ Automatizaciones y datos
Archivo	Descripción
data/ir_cron.xml	Tareas automáticas para actualización de sugerencias.
data/mail_templates.xml	Plantillas de correo para sugerencias enviadas.

🧪 Pruebas automáticas
Ejecuta la suite con pytest o desde Odoo:

bash
Copy code
pytest -v oai_helpdesk_assist/tests/test_assist.py
# o
python odoo/odoo-bin -c odoo.conf -d oai_dev --test-enable -i oai_helpdesk_assist
Incluye:

Validación de modelos.

Verificación de sugerencias y prompts.

Integración de seguridad y permisos.

⚙️ Configuración en VS Code
🧠 Depuración
Agrega en .vscode/launch.json:

json
Copy code
{
    "version": "0.2.0",
    "configurations": [
        {
            "name": "Odoo 19 Debug",
            "type": "python",
            "request": "launch",
            "program": "odoo/odoo-bin",
            "args": [
                "-c", "odoo.conf",
                "-d", "oai_dev",
                "--dev=reload,qweb,assets"
            ],
            "console": "integratedTerminal"
        }
    ]
}
Presiona F5 para iniciar Odoo con recarga automática de código y vistas OWL.

🧭 Quick Reference
Comando	Descripción
-i oai_helpdesk_assist	Instala el módulo.
-u oai_helpdesk_assist	Actualiza el módulo.
--dev=reload,qweb,assets	Habilita modo desarrollador (hot reload + OWL).
pytest -v tests	Ejecuta pruebas unitarias.

🧩 Compatibilidad
Componente	Versión
Odoo	19.0
OWL	v2 (integrado en Odoo 19)
Python	3.10+
PostgreSQL	13+

🗺️ Roadmap
 Integrar API externa de IA (OpenAI / HuggingFace).

 Panel de métricas del asistente (tiempo de respuesta, efectividad).

 Integración con helpdesk.stage para sugerencias contextuales.

 Exportación HTML y reportes automáticos por correo.

⚖️ Licencia
MIT License
Uso libre con atribución. Ajustar si tu organización requiere otra licencia.

👤 Autor
Zeus Andres Guzman Carmona

🧭 “Un módulo bien estructurado refleja la elegancia de su desarrollador.”