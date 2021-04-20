import frappe
nocache = True

def get_context(context):
    context.company = frappe.defaults.get_defaults().company
    context.favicon = frappe.db.get_single_value("Website Settings","favicon")
    user = frappe.session.user
    context.avatar = frappe.db.get_value("User",user,"user_image")