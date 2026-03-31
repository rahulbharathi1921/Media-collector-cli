import shutil
from pathlib import Path

from media_collector_cli.domain.models import CollectedFile


def collect_media(
    source_dir: Path,
    target_dir: Path,
    extensions: set[str],
    dry_run: bool,
) -> list[CollectedFile]:
    if not source_dir.exists():
        raise FileNotFoundError(f"Source directory does not exist: {source_dir}")

    collected: list[CollectedFile] = []
    if not dry_run:
        target_dir.mkdir(parents=True, exist_ok=True)

    index = 0
    for path in sorted(source_dir.rglob("*")):
        if not path.is_file() or path.suffix.lower() not in extensions:
            continue
        target_path = target_dir / f"{index:04d}_{path.name}"
        if not dry_run:
            shutil.copy2(path, target_path)
        collected.append(CollectedFile(source_path=path, target_path=target_path, copied=not dry_run))
        index += 1
    return collected

