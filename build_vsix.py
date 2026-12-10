"""Generate themes, validate quality, and build a standalone .vsix package for Qamari."""

from __future__ import annotations

import json
import zipfile
from pathlib import Path
from xml.sax.saxutils import escape

from src.generate import generate_all

ROOT = Path(__file__).resolve().parent


def _xml_escape(value: str) -> str:
    return escape(value, {'"': "&quot;", "'": "&apos;"})


def main() -> None:
    print("==> Step 1: Generating & validating theme files...")
    generate_all()

    print("==> Step 2: Reading package.json manifest...")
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

    raw_base = "https://raw.githubusercontent.com/HaySamaD/Qamari/main/assets/"
    readme_text = (ROOT / "README.md").read_text(encoding="utf-8")
    readme_text = readme_text.replace('src="assets/', f'src="{raw_base}').replace(
        "](assets/", f"]({raw_base}"
    )

    content_types = """<?xml version="1.0" encoding="utf-8"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
  <Default Extension=".json" ContentType="application/json"/>
  <Default Extension=".png" ContentType="image/png"/>
  <Default Extension=".svg" ContentType="image/svg+xml"/>
  <Default Extension=".md" ContentType="text/markdown"/>
  <Default Extension=".vsixmanifest" ContentType="text/xml"/>
  <Override PartName="/extension/LICENSE" ContentType="text/plain"/>
</Types>
"""

    manifest = f"""<?xml version="1.0" encoding="utf-8"?>
<PackageManifest Version="2.0.0" xmlns="http://schemas.microsoft.com/developer/vsx-schema/2011">
  <Metadata>
    <Identity Language="en-US" Id="{_xml_escape(name)}" Version="{_xml_escape(version)}" Publisher="{_xml_escape(publisher)}" />
    <DisplayName>{_xml_escape(display_name)}</DisplayName>
    <Description xml:space="preserve">{_xml_escape(description)}</Description>
    <Tags>{_xml_escape(tags)}</Tags>
    <Categories>Themes</Categories>
    <Icon>extension/assets/icon.png</Icon>
    <Properties>
      <Property Id="Microsoft.VisualStudio.Code.Engine" Value="{_xml_escape(vscode_engine)}" />
      <Property Id="Microsoft.VisualStudio.Services.Branding.Color" Value="{_xml_escape(banner_color)}" />
      <Property Id="Microsoft.VisualStudio.Services.Branding.Theme" Value="{_xml_escape(banner_theme)}" />
      <Property Id="Microsoft.VisualStudio.Services.Links.Source" Value="{_xml_escape(repo_url)}" />
      <Property Id="Microsoft.VisualStudio.Services.Links.Repository" Value="{_xml_escape(repo_url)}" />
      <Property Id="Microsoft.VisualStudio.Services.Links.Support" Value="{_xml_escape(bugs_url)}" />
    </Properties>
  </Metadata>
  <Installation>
    <InstallationTarget Id="Microsoft.VisualStudio.Code" />
  </Installation>
  <Dependencies />
  <Assets>
    <Asset Type="Microsoft.VisualStudio.Code.Manifest" Path="extension/package.json" Addressable="true" />
    <Asset Type="Microsoft.VisualStudio.Services.Content.Details" Path="extension/README.md" Addressable="true" />
    <Asset Type="Microsoft.VisualStudio.Services.Content.Changelog" Path="extension/CHANGELOG.md" Addressable="true" />
    <Asset Type="Microsoft.VisualStudio.Services.Content.License" Path="extension/LICENSE" Addressable="true" />
    <Asset Type="Microsoft.VisualStudio.Services.Icons.Default" Path="extension/assets/icon.png" Addressable="true" />
  </Assets>
</PackageManifest>
"""

    # Collect core files + dynamically resolve every contributed theme path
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

    print("==> Step 3: Packaging .vsix archive...")
    vsix_path = ROOT / f"{name}-{version}.vsix"
    with zipfile.ZipFile(vsix_path, "w", zipfile.ZIP_DEFLATED) as zf:
        zf.writestr("[Content_Types].xml", content_types)
        zf.writestr("extension.vsixmanifest", manifest)
        zf.writestr("extension/README.md", readme_text)
        for rel in files_to_pack:
            zf.write(ROOT / rel, f"extension/{rel}")

    print(f"[DONE] Built {vsix_path.name} ({vsix_path.stat().st_size:,} bytes) with {len(files_to_pack) + 1} extension files.")


if __name__ == "__main__":
    main()
