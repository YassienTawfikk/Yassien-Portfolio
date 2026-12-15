"""Copy the built public catalogue and its downloadable documents into the MCP checkout."""

import json
from pathlib import Path
from shutil import copyfile
from urllib.parse import unquote, urlparse

from mcp_snapshot import SNAPSHOT_FILENAME


def main():
    root = Path(__file__).resolve().parents[1]
    public = root / "public"
    export = public / SNAPSHOT_FILENAME
    snapshot = json.loads(export.read_text(encoding="utf-8"))
    data_dir = root / "hf-portfolio-mcp" / "data"
    files = data_dir / "files"
    urls = [snapshot["bio"]["cv"]] + [
        credential["download_url"] for credential in snapshot["education"]["credentials"]
        if credential.get("download_url")
    ]
    sources = [(public / unquote(urlparse(url).path).lstrip("/")).resolve() for url in urls]
    names = {source.name for source in sources}
    if len(names) != len(sources):
        raise ValueError("Two public MCP documents have the same filename")
    for source in sources:
        if not source.is_file() or not source.is_relative_to(public):
            raise ValueError(f"Missing portfolio document: {source}")

    files.mkdir(parents=True, exist_ok=True)
    for source in sources:
        copyfile(source, files / source.name)
    for path in files.iterdir():
        if path.is_file() and path.name not in names:
            path.unlink()
    copyfile(export, data_dir / "portfolio.json")
    print(f"Synced the MCP catalogue and {len(sources)} public documents.")


if __name__ == "__main__":
    main()
