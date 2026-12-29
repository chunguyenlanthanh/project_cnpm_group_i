/** @odoo-module **/
import { Component, onMounted, useState } from "@odoo/owl";
import { registry } from "@web/core/registry";
import { useService } from "@web/core/utils/hooks";
import { standardActionServiceProps } from "@web/webclient/actions/action_service";

class StudioLab extends Component {
    static template = "lab_studio_mf02.Preview";
    static props = { ...standardActionServiceProps };

    setup() {
        this.orm = useService("orm");
        this.state = useState({ role: "R1", sample: "M1", rows: [], loading: true, error: false });
        this.request = 0;
        onMounted(() => this.reload());
    }

    changeRole(ev) {
        this.state.role = ev.target.value;
        return this.reload();
    }

    changeSample(ev) {
        this.state.sample = ev.target.value;
        return this.reload();
    }

    async reload() {
        const ticket = ++this.request;
        const { role, sample } = this.state;
        Object.assign(this.state, { rows: [], loading: true, error: false });
        try {
            const rows = await this.orm.call("lab.studio.mf02.preview", "preview", [role, sample]);
            if (ticket === this.request) {
                this.state.rows = rows;
            }
        } catch {
            if (ticket === this.request) {
                this.state.error = true;
            }
        } finally {
            if (ticket === this.request) {
                this.state.loading = false;
            }
        }
    }
}
registry.category("actions").add("lab_studio_mf02.preview", StudioLab);
