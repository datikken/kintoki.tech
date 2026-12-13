# file_editor/urls.py
from django.urls import path
from . import views

app_name = "file_editor"

urlpatterns = [
    path("files/", views.file_browser, name="browser_root"),
    path("files/<path:subpath>/", views.file_browser, name="browser"),
    path("edit/<path:subpath>", views.file_edit, name="edit"),
]