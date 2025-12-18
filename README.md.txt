# Spotify to YouTube Transfer Tool 🎵

Automatically transfer your Spotify playlists to YouTube using Python.

## 🛠️ How to Use

1. **Install Python Libraries:**
   `pip install spotipy google-auth-oauthlib google-api-python-client`

2. **Get Your Google Key (REQUIRED):**
   * Go to [Google Cloud Console](https://console.cloud.google.com/).
   * Create a New Project -> Enable "YouTube Data API v3".
   * Go to "OAuth Consent Screen" -> Add your email to "Test Users".
   * Go to "Credentials" -> Create "OAuth Client ID" (Desktop App).
   * Download the JSON file, rename it to `client_secret.json` and put it in this folder.

3. **Run the App:**
   * Open `main.py` and enter your Spotify ID/Secret.
   * Run `python main.py`
   * Paste your Spotify link!