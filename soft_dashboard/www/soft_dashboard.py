import frappe
nocache = True

def get_context(context):
    context.company = frappe.defaults.get_defaults().company