# Copyright (c) 2025, abhiunaw and Contributors
# See license.txt

import frappe
from frappe.tests import IntegrationTestCase


# On IntegrationTestCase, the doctype test records and all
# link-field test record dependencies are recursively loaded
# Use these module variables to add/remove to/from that list
EXTRA_TEST_RECORD_DEPENDENCIES = []  # eg. ["User"]
IGNORE_TEST_RECORD_DEPENDENCIES = []  # eg. ["User"]



class IntegrationTestdriver(IntegrationTestCase):
	"""
	Integration tests for driver.
	Use this class for testing interactions between multiple components.
	"""

	def test_fullname_is_set_automatically(self):
		test_driver=frappe.get_doc({
			"doctype":"Driver",
			"name1":"Abhinaw",
			"dob":"2004-01-12"
		}).insert()

		self.assertEqual()
