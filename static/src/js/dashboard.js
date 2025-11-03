/** @odoo-module **/
import { registry } from "@web/core/registry";
import { Component, useState, onWillStart } from "@odoo/owl";
import { rpc } from "@web/core/network/rpc";

export class HelpdeskAIDashboard extends Component {
  static template = "oai_helpdesk_assist.Dashboard";
  setup() {
    this.state = useState({ kpis: {}, tickets: [], selected: null, suggestions: [] });
    onWillStart(async () => {
      this.state.kpis = await rpc("/oai_helpdesk_assist/kpis");
      this.state.tickets = await rpc("/oai_helpdesk_assist/tickets");
    });
  }
  async selectTicket(t) {
    this.state.selected = t;
    this.state.suggestions = await rpc("/oai_helpdesk_assist/suggestions", { ticket_id: t.id });
  }
  async generateForSelected() {
    if (!this.state.selected) return;
    await rpc("/oai_helpdesk_assist/generate", { ticket_id: this.state.selected.id });
    await this.selectTicket(this.state.selected);
  }
}
registry.category("actions").add("oai_helpdesk_assist.dashboard_action", HelpdeskAIDashboard);
