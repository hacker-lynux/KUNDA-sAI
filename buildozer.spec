[app]

title = Kunda's AI
package.name = kundasai
package.domain = org.kundasai

source.dir = .
source.include_exts = py,png,jpg,jpeg,kv,atlas,json,txt
source.exclude_dirs = .git,.github,.buildozer,bin

version = 1.0.0

requirements = python3,kivy,pyjnius

orientation = portrait
fullscreen = 0

android.permissions = INTERNET,RECORD_AUDIO
android.api = 35
android.minapi = 23
android.archs = arm64-v8a
android.allow_backup = False

# Keep the build focused on a normal Android APK.
android.release_artifact = apk

[buildozer]

log_level = 2
warn_on_root = 1
      - name: Ignore preview Android build tools
        run: |
          python - <<'PY'
          from pathlib import Path
          import buildozer.targets.android as android

          p = Path(android.__file__)
          s = p.read_text()

          old = "build_tools_versions.append(parse(version))"
          new = """if not parse(version).is_prerelease:
                      build_tools_versions.append(parse(version))"""

          if old not in s:
              raise SystemExit("Could not locate Buildozer code to patch")

          p.write_text(s.replace(old, new, 1))
          print("Preview build-tools filtering enabled")
          PY
