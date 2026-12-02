# Kunda's AI — Android APK project

This project contains the Kivy app source and a GitHub Actions workflow that builds a debug APK.

## Files
- `main.py` — app source copied from `main_android.py`
- `buildozer.spec` — Android packaging configuration
- `.github/workflows/android.yml` — cloud APK build workflow

## Build using GitHub Actions
1. Create a GitHub repository and upload the contents of this folder.
2. Open the repository's **Actions** tab.
3. Select **Build Kunda's AI APK**.
4. Tap **Run workflow** (or push a commit to the `main` branch).
5. When the run finishes, open it and download the `kundasai-debug-apk` artifact.
6. Extract the artifact ZIP to get the APK.

## Important
- This is a **debug APK** for initial testing, not a signed Play Store release.
- The app asks for a Groq API key at runtime. No API key is included in this project.
- Keep the API key private. Anyone using the app needs an appropriate key or a later secure backend arrangement.
- Voice features must be tested on a real Android phone after installation. Android speech recognition may depend on the device's installed speech services and internet connection.
