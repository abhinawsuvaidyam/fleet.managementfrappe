import frappe
from frappe.core.api.file import get_attached_image

@frappe.whitelist()
def get_emoji():
    get_attached_image()
    return "@"



def handle_new_blog_post():
    pass


