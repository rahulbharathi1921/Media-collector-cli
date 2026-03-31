import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from media_collector_cli.application.use_cases import build_target_name, resolve_extensions


class MediaCollectorTests(unittest.TestCase):
    def test_resolve_extensions_for_images(self) -> None:
        extensions = resolve_extensions("images", include_img=False)
        self.assertIn(".jpg", extensions)
        self.assertNotIn(".mp4", extensions)

    def test_build_target_name_is_deterministic(self) -> None:
        name = build_target_name(7, Path("photo.jpg"))
        self.assertEqual(name, "0007_photo.jpg")


if __name__ == "__main__":
    unittest.main()
