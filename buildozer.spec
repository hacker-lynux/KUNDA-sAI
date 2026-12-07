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
      
