from pathlib import Path
from django.conf import settings
from django.core.exceptions import PermissionDenied, SuspiciousFileOperation


def get_safe_path(requested_path: str) -> Path:
    root = Path(settings.FILE_EDITOR_ROOT).resolve()
    candidate = (root / requested_path.lstrip("/")).resolve()

    if root != candidate and root not in candidate.parents:
        raise SuspiciousFileOperation("Path outside allowed root")

    if not getattr(settings, "FILE_EDITOR_FOLLOW_SYMLINKS", False):
        current = root
        for part in candidate.relative_to(root).parts:
            current = current / part
            if current.is_symlink():
                raise PermissionDenied("Symlinks are not allowed")
    return candidate


def check_extension(path: Path):
    allowed = getattr(settings, "FILE_EDITOR_ALLOWED_EXTENSIONS", [])
    if allowed and path.suffix not in allowed:
        raise PermissionDenied(f"Extension {path.suffix} not allowed")