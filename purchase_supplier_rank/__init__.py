# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl.html).

from . import models


def post_init_hook(env):
    partners = env["purchase.order"].search([]).mapped("partner_id")
    partners |= partners.mapped("commercial_partner_id")
    partners._increase_rank("supplier_rank")
