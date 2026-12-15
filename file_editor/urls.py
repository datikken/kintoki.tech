# file_editor/urls.py
from django.urls import path
from . import views

app_name = "file_editor"

urlpatterns = [
    path("files/", views.file_browser, name="browser_root"),
    path("files/<path:subpath>/", views.file_browser, name="browser"),
    path("edit/<path:subpath>", views.file_edit, name="edit"),
    path("rename/<path:subpath>", views.rename_file, name="rename"),
    path("delete/<path:subpath>", views.delete_file, name="delete"),
    path("create-file/", views.create_file, name="create_file_root"),
    path("create-file/<path:subpath>/", views.create_file, name="create_file"),
    path("create-folder/", views.create_folder, name="create_folder_root"),
    path("create-folder/<path:subpath>/", views.create_folder, name="create_folder"),
]