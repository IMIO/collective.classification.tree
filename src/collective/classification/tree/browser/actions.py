# -*- coding: utf-8 -*-

from collective.classification.tree import utils
from plone.app.content.browser.actions import (
    DeleteConfirmationForm as BaseDeleteConfirmationForm,
)
from plone.app.layout.globals.context import ContextState as BaseContextState


class ContextState(BaseContextState):
    def actions(self, category, **kwargs):
        base_actions = super(ContextState, self).actions(category, **kwargs)
        if category in ("user", "portal_tabs", "site_actions"):
            return base_actions
        elif category == "object_buttons":
            actions = [a for a in base_actions if a["id"] in ("delete")]
            return actions
        elif category == "object":
            return [
                {
                    "available": True,
                    "category": "object",
                    "description": "",
                    "icon": "",
                    "title": "View",
                    "url": "{0}/view".format(self.context.absolute_url()),
                    "visible": True,
                    "allowed": True,
                    "link_target": None,
                    "id": "view",
                },
                {
                    "available": True,
                    "category": "object",
                    "description": "",
                    "icon": "",
                    "title": "Edit",
                    "url": "{0}/edit".format(self.context.absolute_url()),
                    "visible": True,
                    "allowed": True,
                    "link_target": None,
                    "id": "edit",
                },
            ]
        else:
            return []

    def _lookupTypeActionTemplate(self, actionId):
        return None

    def is_structural_folder(self):
        return True

    def is_default_page(self):
        """Override since default view is a listing view"""
        return False


class DeleteConfirmationForm(BaseDeleteConfirmationForm):
    """Count the categories of the tree: they are not in the catalog"""

    @property
    def items_to_delete(self):
        return len(utils.iterate_over_tree(self.context))
