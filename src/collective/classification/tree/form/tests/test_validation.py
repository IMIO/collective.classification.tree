# -*- coding: utf-8 -*-

from collective.classification.tree import testing
from collective.classification.tree.form.validation import InlineValidationView
from plone import api

import json
import unittest


class TestInlineValidationView(unittest.TestCase):
    layer = testing.COLLECTIVE_CLASSIFICATION_TREE_FUNCTIONAL_TESTING

    def test___call__(self):
        container = api.content.create(
            title="Container",
            type="ClassificationContainer",
            container=self.layer["portal"],
        )
        request = self.layer["request"]
        for name in ("@@import", "@@import-process"):
            view = container.restrictedTraverse(name + "/@@z3cform_validate_field")
            # wins over the plone.app.z3cform view registered for *
            self.assertIsInstance(view, InlineValidationView)
            # no inline validation on the import forms (the file is not posted):
            # the required file gives no error
            result = view(fname="form.widgets.source")
            self.assertEqual({"errmsg": ""}, json.loads(result))
            self.assertEqual(
                "application/json", request.response.getHeader("Content-Type")
            )
