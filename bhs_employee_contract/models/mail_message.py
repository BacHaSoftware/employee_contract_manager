from odoo import models
from odoo.addons.mail.tools.discuss import Store

class MailMessage(models.Model):
    _inherit = 'mail.message'

    def _store_message_fields(self, res: Store.FieldList, **kwargs):
        """Title of contract messages in Discuss. Odoo 20 no longer stores mail.message.record_name and shows the
        display name of the document, which is a bare date for an employee's hr.version."""
        super()._store_message_fields(res, **kwargs)
        record_by_message = self._record_by_message()
        # sudo: same as the core display_name, the title of the document of an accessible message is allowed
        res.one(
            'thread',
            lambda res: res.attr('display_name', lambda version: version.sudo()._bhs_contract_title()),
            as_thread=True,
            only_data=True,
            # no record for a message without res_id
            predicate=lambda message: message.model == 'hr.version'
            and (version := record_by_message.get(message)) is not None
            and version.sudo().exists().employee_id,
            value=record_by_message.get,
        )
