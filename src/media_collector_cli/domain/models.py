from dataclasses import dataclass
from pathlib import Path


@dataclass(slots=True)
class CollectedFile:
    source_path: Path
    target_path: Path
    copied: bool

