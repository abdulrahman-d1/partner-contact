# Copyright 2021 ForgeFlow S.L.
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl.html).
#
# Vendored from OCA/partner-contact 16.0 and ported to 19.0 by BSO: OCA
# dropped this module at 19.0 with no open migration PR, so BSO carries it
# in local-src.

{
    "name": "Sale Customer Rank",
    "summary": "Update Customer Rank when creating a Sale Order",
    "version": "19.0.1.0.0",
    "category": "Sales",
    "website": "https://github.com/OCA/partner-contact",
    "author": "ForgeFlow, Odoo Community Association (OCA)",
    "license": "AGPL-3",
    "installable": True,
    "depends": ["sale_management"],
    "data": [],
    "post_init_hook": "post_init_hook",
}
