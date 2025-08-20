# Copyright (c) 2025, sohail and contributors
# For license information, please see license.txt

# import frappe
import frappe
from frappe.model.document import Document

class Complaint(Document):
    def autoname(self):
        # Custom format: CMP-2025-00001
        last_id = frappe.db.sql(""" 
            SELECT MAX(name) FROM `tabComplaint` 
            WHERE name LIKE 'CMP-2025-%'
        """)[0][0]

        if last_id:
            last_num = int(last_id.split("-")[-1])
        else:
            last_num = 0

        new_num = str(last_num + 1).zfill(5)
        self.name = f"CMP-2025-{new_num}"
