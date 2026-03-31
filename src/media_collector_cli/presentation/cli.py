from pathlib import Path

import typer

from media_collector_cli.application.use_cases import resolve_extensions
from media_collector_cli.infrastructure.collector import collect_media

app = typer.Typer(help="Collect media files from nested folders into one output directory.")


@app.command()
def collect(
    source_dir: Path = typer.Argument(..., exists=True, file_okay=False, help="Source directory to scan."),
    target_dir: Path = typer.Argument(..., help="Directory that will receive collected files."),
    preset: str = typer.Option("all", "--preset", help="One of: all, images, videos."),
    include_img: bool = typer.Option(True, "--include-img/--no-include-img", help="Include .img files in all mode."),
    dry_run: bool = typer.Option(False, "--dry-run", help="Preview operations without copying files."),
) -> None:
    extensions = resolve_extensions(preset, include_img)
    collected = collect_media(source_dir, target_dir, extensions, dry_run)
    for item in collected:
        action = "Would copy" if dry_run else "Copied"
        typer.echo(f"{action}: {item.source_path} -> {item.target_path}")
    typer.echo(f"Total files matched: {len(collected)}")


def main() -> None:
    app()


if __name__ == "__main__":
    main()

