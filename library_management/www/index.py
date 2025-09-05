import frappe

def get_context(context):
    context.vehicle_list = frappe.get_list(
        "vehicle",   # 👈 use the *exact* Doctype name
        # filters={"status": "Active"},
        fields=["brand", "model", "year", "route"],
        order_by="brand"
    )
    return context

