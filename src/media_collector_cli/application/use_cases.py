from pathlib import Path

IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".gif", ".bmp", ".webp"}
VIDEO_EXTENSIONS = {".mp4", ".mov", ".avi", ".mkv"}


def resolve_extensions(preset: str, include_img: bool) -> set[str]:
    if preset == "images":
        return IMAGE_EXTENSIONS
    if preset == "videos":
        return VIDEO_EXTENSIONS
    extensions = IMAGE_EXTENSIONS | VIDEO_EXTENSIONS
    if include_img:
        extensions.add(".img")
    return extensions


def build_target_name(index: int, source_path: Path) -> str:
    return f"{index:04d}_{source_path.name}"

