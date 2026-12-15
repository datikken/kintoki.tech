# file_editor/views.py
from pathlib import Path
import shutil
from django.conf import settings
from django.contrib.admin.views.decorators import staff_member_required
from django.core.exceptions import PermissionDenied
from django.http import Http404, HttpResponseBadRequest, JsonResponse
from django.shortcuts import render, redirect
from django.views.decorators.http import require_http_methods
from .utils import get_safe_path, check_extension


def build_breadcrumbs(rel_path):
    """Build breadcrumb navigation from path"""
    breadcrumbs = []
    if rel_path:
        parts = rel_path.split("/")
        accumulated = ""
        for part in parts:
            if part:
                accumulated = accumulated + "/" + part if accumulated else part
                breadcrumbs.append({
                    "name": part,
                    "path": accumulated,
                })
    return breadcrumbs


def build_folder_breadcrumbs(rel_path):
    """Build breadcrumb navigation for folders only (excludes file)"""
    breadcrumbs = []
    if rel_path:
        # Get parent directory path (remove filename)
        parent_path = str(Path(rel_path).parent)
        if parent_path and parent_path != ".":
            parts = parent_path.split("/")
            accumulated = ""
            for part in parts:
                if part:
                    accumulated = accumulated + "/" + part if accumulated else part
                    breadcrumbs.append({
                        "name": part,
                        "path": accumulated,
                    })
    return breadcrumbs


@staff_member_required
@require_http_methods(["GET"])
def file_browser(request, subpath=""):
    root = Path(settings.FILE_EDITOR_ROOT).resolve()
    current = get_safe_path(subpath)
    if not current.is_dir():
        raise Http404

    entries = []
    for item in sorted(current.iterdir(), key=lambda p: (p.is_file(), p.name.lower())):
        entries.append({
            "name": item.name,
            "is_dir": item.is_dir(),
            "rel": str(item.relative_to(root)),
            "size": item.stat().st_size if item.is_file() else None,
        })

    breadcrumbs = build_breadcrumbs(subpath)

    return render(request, "file_editor/browser.html", {
        "entries": entries,
        "current": current,
        "rel_path": subpath,
        "parent": str(Path(subpath).parent) if subpath else None,
        "breadcrumbs": breadcrumbs,
    })


@staff_member_required
def file_edit(request, subpath):
    path = get_safe_path(subpath)
    check_extension(path)

    if not path.is_file():
        raise Http404

    max_size = getattr(settings, "FILE_EDITOR_MAX_SIZE", 1_000_000)
    if path.stat().st_size > max_size:
        return HttpResponseBadRequest("File too large to edit in browser")

    if request.method == "POST":
        new_content = request.POST.get("content", "")
        if len(new_content.encode("utf-8")) > max_size:
            return HttpResponseBadRequest("Content too large")

        tmp = path.with_suffix(path.suffix + ".tmp")
        tmp.write_text(new_content, encoding="utf-8")
        tmp.replace(path)
        return JsonResponse({"status": "saved"})

    content = path.read_text(encoding="utf-8", errors="replace")
    folder_breadcrumbs = build_folder_breadcrumbs(subpath)
    
    return render(request, "file_editor/edit.html", {
        "rel_path": subpath,
        "content": content,
        "filename": path.name,
        "breadcrumbs": folder_breadcrumbs,
    })


@staff_member_required
@require_http_methods(["POST"])
def rename_file(request, subpath):
    """Rename a file or folder"""
    path = get_safe_path(subpath)
    if not path.exists():
        raise Http404

    new_name = request.POST.get("new_name", "").strip()
    if not new_name or "/" in new_name or "\\" in new_name:
        return HttpResponseBadRequest("Invalid name")

    new_path = path.parent / new_name
    if new_path.exists():
        return HttpResponseBadRequest("File/folder already exists")

    try:
        path.rename(new_path)
        return JsonResponse({"status": "renamed", "new_path": str(new_path.relative_to(Path(settings.FILE_EDITOR_ROOT).resolve()))})
    except Exception as e:
        return HttpResponseBadRequest(f"Rename failed: {str(e)}")


@staff_member_required
@require_http_methods(["POST"])
def delete_file(request, subpath):
    """Delete a file or folder"""
    path = get_safe_path(subpath)
    if not path.exists():
        raise Http404

    try:
        if path.is_dir():
            shutil.rmtree(path)
        else:
            path.unlink()
        return JsonResponse({"status": "deleted"})
    except Exception as e:
        return HttpResponseBadRequest(f"Delete failed: {str(e)}")


@staff_member_required
@require_http_methods(["POST"])
def create_file(request, subpath=""):
    """Create a new file"""
    parent = get_safe_path(subpath)
    if not parent.is_dir():
        raise Http404

    filename = request.POST.get("filename", "").strip()
    if not filename or "/" in filename or "\\" in filename:
        return HttpResponseBadRequest("Invalid filename")

    file_path = parent / filename
    if file_path.exists():
        return HttpResponseBadRequest("File already exists")

    try:
        file_path.write_text("", encoding="utf-8")
        return JsonResponse({"status": "created", "path": str(file_path.relative_to(Path(settings.FILE_EDITOR_ROOT).resolve()))})
    except Exception as e:
        return HttpResponseBadRequest(f"Create failed: {str(e)}")


@staff_member_required
@require_http_methods(["POST"])
def create_folder(request, subpath=""):
    """Create a new folder"""
    parent = get_safe_path(subpath)
    if not parent.is_dir():
        raise Http404

    foldername = request.POST.get("foldername", "").strip()
    if not foldername or "/" in foldername or "\\" in foldername:
        return HttpResponseBadRequest("Invalid folder name")

    folder_path = parent / foldername
    if folder_path.exists():
        return HttpResponseBadRequest("Folder already exists")

    try:
        folder_path.mkdir()
        return JsonResponse({"status": "created", "path": str(folder_path.relative_to(Path(settings.FILE_EDITOR_ROOT).resolve()))})
    except Exception as e:
        return HttpResponseBadRequest(f"Create failed: {str(e)}")
