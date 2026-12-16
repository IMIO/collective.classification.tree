# -*- coding: utf-8 -*-
"""Setup tests for this package."""
from collective.classification.tree.testing import (  # noqa: E501
    COLLECTIVE_CLASSIFICATION_TREE_INTEGRATION_TESTING,
)
from plone import api
from plone.app.testing import setRoles
from plone.app.testing import TEST_USER_ID
from plone.base.utils import get_installer

import unittest


ACTIONS = (
    "classification.import",
    "classification.tree.add",
    "classification.tree.refresh_cache",
)
TYPES = ("ClassificationCategory", "ClassificationContainer")


class TestSetup(unittest.TestCase):
    """Test that collective.classification.tree is properly installed."""

    layer = COLLECTIVE_CLASSIFICATION_TREE_INTEGRATION_TESTING

    def setUp(self):
        """Custom shared utility setup for tests."""
        self.portal = self.layer["portal"]
        self.installer = get_installer(self.portal, self.layer["request"])

    def test_product_installed(self):
        """Test if collective.classification.tree is installed."""
        self.assertTrue(
            self.installer.is_product_installed("collective.classification.tree")
        )

    def test_restapi_installed(self):
        """The listing calls @tree: "Use REST API" for every role"""
        self.assertTrue(self.installer.is_product_installed("plone.restapi"))

    def test_browserlayer(self):
        """Test that ICollectiveClassificationTreeLayer is registered."""
        from collective.classification.tree.interfaces import (
            ICollectiveClassificationTreeLayer,
        )
        from plone.browserlayer import utils

        self.assertIn(ICollectiveClassificationTreeLayer, utils.registered_layers())

    def test_actions(self):
        """Test that the actions of the Actions menu are added."""
        object_buttons = api.portal.get_tool("portal_actions").object_buttons
        for action_id in ACTIONS:
            self.assertIn(action_id, object_buttons)

    def test_catalog(self):
        """Test that the index and the column of the categories are added."""
        catalog = api.portal.get_tool("portal_catalog")
        self.assertIn("classification_categories", catalog.indexes())
        self.assertIn("classification_categories", catalog.schema())

    def test_types(self):
        """Test that the types are added."""
        for portal_type in TYPES:
            self.assertIn(portal_type, api.portal.get_tool("portal_types"))


class TestUninstall(unittest.TestCase):

    layer = COLLECTIVE_CLASSIFICATION_TREE_INTEGRATION_TESTING

    def setUp(self):
        self.portal = self.layer["portal"]
        roles_before = api.user.get_roles(TEST_USER_ID)
        setRoles(self.portal, TEST_USER_ID, ["Manager"])
        self.installer = get_installer(self.portal, self.layer["request"])
        self.installer.uninstall_product("collective.classification.tree")
        setRoles(self.portal, TEST_USER_ID, roles_before)

    def test_product_uninstalled(self):
        """Test if collective.classification.tree is cleanly uninstalled."""
        self.assertFalse(
            self.installer.is_product_installed("collective.classification.tree")
        )

    def test_browserlayer_removed(self):
        """Test that ICollectiveClassificationTreeLayer is removed."""
        from collective.classification.tree.interfaces import (
            ICollectiveClassificationTreeLayer,
        )
        from plone.browserlayer import utils

        self.assertNotIn(ICollectiveClassificationTreeLayer, utils.registered_layers())

    def test_actions_removed(self):
        """Test that the actions of the Actions menu are removed."""
        object_buttons = api.portal.get_tool("portal_actions").object_buttons
        for action_id in ACTIONS:
            self.assertNotIn(action_id, object_buttons)

    def test_catalog_removed(self):
        """Test that the index and the column of the categories are removed."""
        catalog = api.portal.get_tool("portal_catalog")
        self.assertNotIn("classification_categories", catalog.indexes())
        self.assertNotIn("classification_categories", catalog.schema())

    def test_types_kept(self):
        """The classification trees stay in the site: their types too."""
        for portal_type in TYPES:
            self.assertIn(portal_type, api.portal.get_tool("portal_types"))
