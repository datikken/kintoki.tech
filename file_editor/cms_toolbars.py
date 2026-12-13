# file_editor/cms_toolbars.py
from cms.toolbar_base import CMSToolbar
from cms.toolbar_pool import toolbar_pool
from cms.cms_toolbars import ADMIN_MENU_IDENTIFIER, ADMINISTRATION_BREAK
from cms.toolbar.items import Break
from django.urls import reverse
from django.utils.translation import gettext_lazy as _


@toolbar_pool.register
class FileEditorToolbar(CMSToolbar):
    def populate(self):
        # Find the existing "Site" (Admin) menu in the CMS toolbar
        admin_menu = self.toolbar.get_or_create_menu(
            ADMIN_MENU_IDENTIFIER, _("Site")
        )

        # Find a good spot to insert our item (after the Administration break)
        position = admin_menu.find_first(Break, identifier=ADMINISTRATION_BREAK)

        # Add our link. It will open the editor in the CMS sideframe.
        url = reverse("file_editor:browser_root")
        admin_menu.add_sideframe_item(
            _("System File Editor"),
            url=url,
            position=position
        )