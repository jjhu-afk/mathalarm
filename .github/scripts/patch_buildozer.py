"""Enable p4a's application XML option in the Buildozer container.

python-for-android supports --extra-manifest-application-xml, while the
current Buildozer frontend does not expose the matching spec setting.
"""

from pathlib import Path

import buildozer.targets.android


source = Path(buildozer.targets.android.__file__)
contents = source.read_text()
anchor = "        # support for extra-manifest-application-arguments\n"
addition = """        # Application child elements (receivers and services)
        extra_application_xml = self.buildozer.config.get(
            'app', 'android.extra_manifest_application_xml', fallback='')
        if extra_application_xml:
            cmd.append('--extra-manifest-application-xml')
            cmd.append(open(extra_application_xml, 'rt').read())
"""

if contents.count(anchor) != 1:
    raise RuntimeError("Unsupported Buildozer version: manifest hook not found")
contents = contents.replace(anchor, addition + anchor, 1)

# Buildozer currently picks the newest SDK build-tools preview and passes its
# normalized version (for example 38.0.0rc1) to sdkmanager, which expects the
# package name 38.0.0-rc1. Use the stable build-tools version used with API 36.
version_anchor = "            build_tools_versions.append(parse(version))\n"
version_replacement = "            if version == '36.0.0':\n                build_tools_versions.append(parse(version))\n"
if contents.count(version_anchor) != 1:
    raise RuntimeError("Unsupported Buildozer version: build-tools hook not found")
contents = contents.replace(version_anchor, version_replacement, 1)

source.write_text(contents)
print("Enabled Buildozer application XML support:", source)
