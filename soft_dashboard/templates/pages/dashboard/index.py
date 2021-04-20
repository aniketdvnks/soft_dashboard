import frappe
from frappe import _

def get_context(context):
    if frappe.session.user=='Guest':
        frappe.throw(_("You need to be logged in to access this page"), frappe.PermissionError)
    else:
        context.count = frappe.db.count("Operations")
        context.import_count = frappe.db.count("Operations", {'job_type': 'Import'})
        context.export_count = frappe.db.count("Operations", {'job_type': 'Export'})
        context.air_shipments = frappe.db.get_all("Operations",filters={
            "mode_of_shipment":"Air"},
            fields=['name','job_type','flight_number','customer','port_of_loading','destination_country'])
        context.sea_shipments = frappe.db.get_all("Operations",filters={
            "mode_of_shipment":"Sea"},
            fields=['name','job_type','voyage_number','customer','port_of_loading','destination_country'])