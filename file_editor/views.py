# file_editor/views.py
from pathlib import Path
from django.conf import settings
from django.contrib.admin.views.decorators import staff_member_required
from django.core.exceptions import PermissionDenied
from django.http import Http404, HttpResponseBadRequest, JsonResponse
from django.shortcuts import render
from django.views.decorators.http import require_http_methods
from .utils import get_safe_path, check_extension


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

    return render(request, "file_editor/browser.html", {
        "entries": entries,
        "current": current,
        "rel_path": subpath,
        "parent": str(Path(subpath).parent) if subpath else None,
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
    return render(request, "file_editor/edit.html", {
        "rel_path": subpath,
        "content": content,
        "filename": path.name,
    })