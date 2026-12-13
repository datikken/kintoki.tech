"""Root URL configuration."""
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path
from django.views.i18n import JavaScriptCatalog

urlpatterns = [
    # Django admin
    path("admin/", admin.site.urls),
    path("syseditor/", include("file_editor.urls")),
    # Auth / registration
    path("accounts/", include("users.urls")),
    # i18n JS catalog (used by admin / frontend widgets)
    path("jsi18n/", JavaScriptCatalog.as_view(), name="javascript-catalog"),
    # django-filer file serving
    path("filer/", include("filer.urls")),
    # django CMS catch-all must be last
    path("", include("cms.urls")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
