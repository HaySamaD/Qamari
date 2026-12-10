"""Build a standalone .vsix package for the Lunaris VS Code theme."""

import json
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def main() -> None:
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

    raw_base = "https://raw.githubusercontent.com/HaySamaD/Lunaris/main/assets/"
    readme_text = (ROOT / "README.md").read_text(encoding="utf-8")
    readme_text = readme_text.replace('src="assets/', f'src="{raw_base}').replace("](assets/", f"]({raw_base}")

    content_types = """<?xml version="1.0" encoding="utf-8"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
  <Default Extension=".json" ContentType="application/json"/>
  <Default Extension=".png" ContentType="image/png"/>
  <Default Extension=".md" ContentType="text/markdown"/>
  <Default Extension=".vsixmanifest" ContentType="text/xml"/>
  <Override PartName="/extension/LICENSE" ContentType="text/plain"/>
</Types>
"""

    manifest = f"""<?xml version="1.0" encoding="utf-8"?>
<PackageManifest Version="2.0.0" xmlns="http://schemas.microsoft.com/developer/vsx-schema/2011">
  <Metadata>
    <Identity Language="en-US" Id="{name}" Version="{version}" Publisher="{publisher}" />
    <DisplayName>{display_name}</DisplayName>
    <Description xml:space="preserve">{description}</Description>
    <Tags>{tags}</Tags>
    <Categories>Themes</Categories>
    <Icon>extension/assets/icon.png</Icon>
    <Properties>
      <Property Id="Microsoft.VisualStudio.Code.Engine" Value="{pkg['engines']['vscode']}" />
      <Property Id="Microsoft.VisualStudio.Services.Branding.Color" Value="{banner_color}" />
      <Property Id="Microsoft.VisualStudio.Services.Branding.Theme" Value="{banner_theme}" />
      <Property Id="Microsoft.VisualStudio.Services.Links.Source" Value="{repo_url}" />
      <Property Id="Microsoft.VisualStudio.Services.Links.Repository" Value="{repo_url}" />
      <Property Id="Microsoft.VisualStudio.Services.Links.Support" Value="{bugs_url}" />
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

    files_to_pack = [
        "package.json",
        "CHANGELOG.md",
        "LICENSE",
        "assets/icon.png",
        "assets/preview.png",
        "themes/lunaris-theme.json",
    ]

    vsix_path = ROOT / f"{name}-{version}.vsix"
    with zipfile.ZipFile(vsix_path, "w", zipfile.ZIP_DEFLATED) as zf:
        zf.writestr("[Content_Types].xml", content_types)
        zf.writestr("extension.vsixmanifest", manifest)
        zf.writestr("extension/README.md", readme_text)
        for rel in files_to_pack:
            zf.write(ROOT / rel, f"extension/{rel}")

    print(f"Built {vsix_path.name} ({vsix_path.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
