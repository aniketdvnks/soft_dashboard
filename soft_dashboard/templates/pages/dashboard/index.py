import frappe

def get_context():
    context.live_project = frappe.db.get_list('Project',
                                            fields=['count(name) as count', 'status']
                                        )