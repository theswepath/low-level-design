#!/usr/bin/env python3
"""Connect the YouTube channel. Run it yourself in Cloud Shell:  python3 infra/youtube_signin.py

It stores the sign-in in Secret Manager. Never paste the values it asks for into a chat or a file.
"""
import base64, getpass, hashlib, json, secrets, subprocess, urllib.parse as up, urllib.request as ur

REDIRECT = "http://127.0.0.1:8765/"
SCOPES = "https://www.googleapis.com/auth/youtube.upload https://www.googleapis.com/auth/youtube.readonly"


def call(url, data=None, headers=None):
    req = ur.Request(url, up.urlencode(data).encode() if data else None, headers or {})
    with ur.urlopen(req, timeout=30) as r:
        return json.load(r)


cid = input("OAuth client ID (Desktop app): ").strip()
sec = getpass.getpass("OAuth client secret (hidden): ").strip()
verifier, state = secrets.token_urlsafe(64), secrets.token_urlsafe(24)
challenge = base64.urlsafe_b64encode(hashlib.sha256(verifier.encode()).digest()).rstrip(b"=").decode()
print("\n1. Open this address and choose the channel you want to publish to:\n")
print("https://accounts.google.com/o/oauth2/v2/auth?" + up.urlencode({
    "client_id": cid, "redirect_uri": REDIRECT, "response_type": "code", "scope": SCOPES, "access_type": "offline",
    "prompt": "consent", "state": state, "code_challenge": challenge, "code_challenge_method": "S256"}))
print("\n2. The last page will fail to load. That is expected. Copy its full address from the address bar.")
q = up.parse_qs(up.urlparse(getpass.getpass("3. Paste that address here (hidden): ").strip()).query)
if q.get("state") != [state] or "code" not in q:
    raise SystemExit("That address is not from this sign-in. Run the script again.")
tok = call("https://oauth2.googleapis.com/token", {
    "client_id": cid, "client_secret": sec, "code": q["code"][0], "code_verifier": verifier,
    "grant_type": "authorization_code", "redirect_uri": REDIRECT})
if "refresh_token" not in tok:
    raise SystemExit("Google did not return a long-lived sign-in. Run the script again.")
ch = call("https://www.googleapis.com/youtube/v3/channels?part=snippet&mine=true",
          headers={"Authorization": "Bearer " + tok["access_token"]}).get("items", [])
if len(ch) != 1:
    raise SystemExit("That account has no YouTube channel.")
if input(f"\nChannel: {ch[0]['snippet']['title']}. Is this right? (yes/no) ").strip().lower() != "yes":
    raise SystemExit("Nothing saved.")
subprocess.run(["gcloud", "secrets", "versions", "add", "youtube-oauth", "--data-file=-"], check=True,
               input=json.dumps({"client_id": cid, "client_secret": sec, "refresh_token": tok["refresh_token"]}).encode())
print("\nSaved in Secret Manager. Now run setup.sh again with:\n  YOUTUBE_CHANNEL_ID=" + ch[0]["id"])
