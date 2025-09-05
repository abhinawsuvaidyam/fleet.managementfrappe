# Copyright (c) 2025, abhiunaw and contributors
# For license information, please see license.txt

import frappe
from frappe import _


def execute(filters: dict | None = None):
	"""Return columns and data for the report.

	This is the main entry point for the report. It accepts the filters as a
	dictionary and should return columns and data. It is called by the framework
	every time the report is refreshed or a filter is updated.
	"""
	columns = get_columns()
	data = get_data()
	rides=get_ride()

	revenue_by_model={}

	for ride in rides:
		if ride.brand in revenue_by_model:
			revenue_by_model[ride.brand] +=ride.total_amount
	else:
		revenue_by_model[ride.brand]=ride.total_amount

	[{"brand":brand,"revenue":revenue} for brand,revenue in revenue_by_model.items()]

	chart=get_chart(data)

	return columns, data,None,chart,None


def get_columns() -> list[dict]:
	"""Return columns for the report.

	One field definition per column, just like a DocType field definition.
	"""
	return [
		{
			"label": _("Brand"),
			"fieldname": "brand",
			"fieldtype": "Data",
			"width":150
		},
		{
			"label": _("Revenue"),
			"fieldname": "revenue",
			"fieldtype": "currency",
		},
	]


def get_data() -> list[list]:
	"""Return data for the report.

	The report data is a list of rows, with each row being a list of cell values.
	"""
	return [
        {"brand": "Mahindra", "revenue": 100},
        {"brand": "TATA", "revenue": 1000},
    ]

def get_ride():
	rides=frappe.get_all("Ride",fields=["vehicle"])
	return rides

def get_chart(data):
	return {
		"data": {
			"labels": [d["brand"] for d in data],
			"datasets": [{"name": "Revenue By Model", "values": [d["revenue"]for d in data]}]
		},
		"type": "pie"
	}


