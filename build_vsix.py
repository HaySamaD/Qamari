"""Generate themes, validate quality, docs & license, and build a standalone .vsix package for Qamari."""

from __future__ import annotations

import json
import re
import zipfile
from pathlib import Path
from xml.sax.saxutils import escape
import xml.etree.ElementTree as ET
BAD_URL_RE = re.compile(r"\[(" + "ht" + r"tps?://[^\]\s]+)\]\(\1\)")


def _validate_xml_and_urls(label: str, text: str, parse_xml: bool = False) -> None:
    if BAD_URL_RE.search(text):
        raise ValueError(f"{label} contains corrupted Markdown-wrapped URLs.")
    if parse_xml:
        ET.fromstring(text)

from src.generate import generate_all

ROOT = Path(__file__).resolve().parent
FENCE_RE = re.compile(r"^[ \t]*" + ("\x60" * 3))


def _xml_escape(value: str) -> str:
    return escape(value, {'"': '&quot;', "'": '&apos;'})


def _validate_license(license_text: str) -> None:
    normalized = " ".join(license_text.split())
    required_clauses = (
        "MIT License",
        "Copyright (c) 2026 Abdellah Ryahi",
        'THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND',
        "IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE",
    )
    for clause in required_clauses:
        if clause not in normalized:
            raise ValueError(f"LICENSE is missing required legal clause: {clause!r}")


def _validate_readme(readme_text: str, version: str) -> None:
    if "[google.com/search](https://google.com/search)" in readme_text:
        raise ValueError("README.md contains an accidental Google search URL.")

    fence_lines = [line for line in readme_text.splitlines() if FENCE_RE.match(line)]
    if len(fence_lines) % 2 != 0:
        raise ValueError("README.md has an unclosed Markdown code fence.")

    in_code = False
    for idx, line in enumerate(readme_text.splitlines(), 1):
        if FENCE_RE.match(line):
            in_code = not in_code
            continue
        if in_code and re.search(r"\[https?://[^\]]+\]\(https?://", line):
            raise ValueError(
                f"README.md line {idx} contains Markdown link syntax inside a code block."
            )

    if f"version-{version}-" not in readme_text:
        raise ValueError(
            f"README.md version badge does not match package.json version '{version}'."
        )

    if "](LICENSE)" not in readme_text:
        raise ValueError("README.md must link directly to the local LICENSE file.")


def main() -> None:
    print("==> Step 1: Generating & validating theme files...")
    generate_all()

    print("==> Step 2: Reading package.json & validating README.md + LICENSE...")
    pkg = json.loads((ROOT / "package.json").read_text(encoding="utf-8-sig"))
    name = pkg["name"]
    version = pkg["version"]
    publisher = pkg["publisher"]
    display_name = pkg["displayName"]
    description = pkg["description"]
    tags = ",".join(pkg.get("keywords", []))
    banner_color = pkg.get("galleryBanner", {}).get("color", "#1c2130")
    banner_theme = pkg.get("galleryBanner", {}).get("theme", "dark")
    repo_url = pkg.get("repository", {}).get("url", "")
    bugs_url = pkg.get("bugs", {}).get("url", "")
    vscode_engine = pkg["engines"]["vscode"]

    license_text = (ROOT / "LICENSE").read_text(encoding="utf-8")
    _validate_license(license_text)

    raw_base = "https://raw.githubusercontent.com/HaySamaD/Qamari/main/assets/"
    blob_base = "https://github.com/HaySamaD/Qamari/blob/main/"
    readme_text = (ROOT / "README.md").read_text(encoding="utf-8")
    _validate_readme(readme_text, version)

    readme_text = (
        readme_text.replace('src="assets/', f'src="{raw_base}')
        .replace("](assets/", f"]({raw_base}")
        .replace("](LICENSE)", f"]({blob_base}LICENSE)")
        .replace("](CONTRIBUTING.md)", f"]({blob_base}CONTRIBUTING.md)")
    )

    content_types = "\n".join([
        '<?xml version="1.0" encoding="utf-8"?>',
        '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">',
        '  <Default Extension=".json" ContentType="application/json"/>',
        '  <Default Extension=".png" ContentType="image/png"/>',
        '  <Default Extension=".svg" ContentType="image/svg+xml"/>',
        '  <Default Extension=".md" ContentType="text/markdown"/>',
        '  <Default Extension=".vsixmanifest" ContentType="text/xml"/>',
        '  <Override PartName="/extension/LICENSE" ContentType="text/plain"/>',
        "</Types>",
        "",
    ])

    manifest = "\n".join([
        '<?xml version="1.0" encoding="utf-8"?>',
        '<PackageManifest Version="2.0.0" xmlns="http://schemas.microsoft.com/developer/vsx-schema/2011">',
        "  <Metadata>",
        f'    <Identity Language="en-US" Id="{_xml_escape(name)}" Version="{_xml_escape(version)}" Publisher="{_xml_escape(publisher)}" />',
        f"    <DisplayName>{_xml_escape(display_name)}</DisplayName>",
        f'    <Description xml:space="preserve">{_xml_escape(description)}</Description>',
        f"    <Tags>{_xml_escape(tags)}</Tags>",
        "    <Categories>Themes</Categories>",
        "    <GalleryFlags>Public</GalleryFlags>",
        "    <Icon>extension/assets/icon.png</Icon>",
        "    <Properties>",
        f'      <Property Id="Microsoft.VisualStudio.Code.Engine" Value="{_xml_escape(vscode_engine)}" />',
        f'      <Property Id="Microsoft.VisualStudio.Services.Branding.Color" Value="{_xml_escape(banner_color)}" />',
        f'      <Property Id="Microsoft.VisualStudio.Services.Branding.Theme" Value="{_xml_escape(banner_theme)}" />',
        f'      <Property Id="Microsoft.VisualStudio.Services.Links.Source" Value="{_xml_escape(repo_url)}" />',
        f'      <Property Id="Microsoft.VisualStudio.Services.Links.Repository" Value="{_xml_escape(repo_url)}" />',
        f'      <Property Id="Microsoft.VisualStudio.Services.Links.Support" Value="{_xml_escape(bugs_url)}" />',
        "    </Properties>",
        "  </Metadata>",
        "  <Installation>",
        '    <InstallationTarget Id="Microsoft.VisualStudio.Code" />',
        "  </Installation>",
        "  <Dependencies />",
        "  <Assets>",
        '    <Asset Type="Microsoft.VisualStudio.Code.Manifest" Path="extension/package.json" Addressable="true" />',
        '    <Asset Type="Microsoft.VisualStudio.Services.Content.Details" Path="extension/README.md" Addressable="true" />',
        '    <Asset Type="Microsoft.VisualStudio.Services.Content.Changelog" Path="extension/CHANGELOG.md" Addressable="true" />',
        '    <Asset Type="Microsoft.VisualStudio.Services.Content.License" Path="extension/LICENSE" Addressable="true" />',
        '    <Asset Type="Microsoft.VisualStudio.Services.Icons.Default" Path="extension/assets/icon.png" Addressable="true" />',
        "  </Assets>",
        "</PackageManifest>",
        "",
    ])

    files_to_pack: list[str] = [
        "package.json",
        "CHANGELOG.md",
        "LICENSE",
        "assets/icon.png",
        "assets/preview.png",
    ]

    contributes = pkg.get("contributes", {})
    for theme_entry in contributes.get("themes", []):
        rel_path = (ROOT / theme_entry["path"]).resolve().relative_to(ROOT).as_posix()
        if rel_path not in files_to_pack:
            files_to_pack.append(rel_path)

    for rel in files_to_pack:
        full_path = ROOT / rel
        if not full_path.is_file():
            raise FileNotFoundError(f"Missing required file for VSIX package: {rel}")

    _validate_xml_and_urls("[Content_Types].xml", content_types, parse_xml=True)
    _validate_xml_and_urls("extension.vsixmanifest", manifest, parse_xml=True)
    _validate_xml_and_urls("package.json", (ROOT / "package.json").read_text(encoding="utf-8-sig"))
    _validate_xml_and_urls("README.md", readme_text)

    print("==> Step 3: Packaging .vsix archive...")
    vsix_path = ROOT / f"{name}-{version}.vsix"
    with zipfile.ZipFile(vsix_path, "w", zipfile.ZIP_DEFLATED) as zf:
        zf.writestr("[Content_Types].xml", content_types)
        zf.writestr("extension.vsixmanifest", manifest)
        zf.writestr("extension/README.md", readme_text)
        for rel in files_to_pack:
            zf.write(ROOT / rel, f"extension/{rel}")

    print(
        f"[DONE] Built {vsix_path.name} ({vsix_path.stat().st_size:,} bytes) "
        f"with {len(files_to_pack) + 1} extension files."
    )


if __name__ == "__main__":
    main()
