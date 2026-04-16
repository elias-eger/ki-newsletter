import json, subprocess, datetime, pathlib, os, sys

newsletter_path = pathlib.Path('/tmp/newsletter.txt')

if not newsletter_path.exists():
    print("FEHLER: /tmp/newsletter.txt nicht gefunden.")
    sys.exit(1)

newsletter = newsletter_path.read_text()
api_key = os.environ.get("RESEND_API_KEY")

if not api_key:
    print("FEHLER: Umgebungsvariable RESEND_API_KEY nicht gesetzt.")
    sys.exit(1)

now = datetime.datetime.now()
kw = now.isocalendar()[1]
year = now.year

payload = {
    "from": "KI-Newsletter <onboarding@resend.dev>",
    "to": ["elias@saveoursocials.de"],
    "subject": f"KI-News fuer Cutter & Motion Designer | KW {kw} {year}",
    "text": newsletter
}

result = subprocess.run(
    ["curl", "-s", "-X", "POST", "https://api.resend.com/emails",
     "-H", f"Authorization: Bearer {api_key}",
     "-H", "Content-Type: application/json",
     "-d", json.dumps(payload)],
    capture_output=True, text=True
)

print("Resend API Response:", result.stdout)

if '"id"' in result.stdout:
    print("E-Mail erfolgreich versendet.")
else:
    print("FEHLER beim Versenden.")
    sys.exit(1)
