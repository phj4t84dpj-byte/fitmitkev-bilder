# /// script
# dependencies = ["requests"]
# ///
# Nur lesen: Wie viel vom Hugging-Face-Guthaben ist in diesem Monat verbraucht? Gibt keine Namen, Mails oder Schlüssel aus.
import os, requests
H = {'Authorization': 'Bearer ' + os.environ['HF_TOKEN']}
w = requests.get('https://huggingface.co/api/whoami-v2', headers=H, timeout=60).json()
print({k: w.get(k) for k in ('isPro', 'canPay', 'periodEnd', 'billingMode')})
for u in ('https://huggingface.co/api/settings/billing/usage', 'https://huggingface.co/api/settings/billing/usage-v2', 'https://huggingface.co/api/settings/billing/usage/live'):
    try:
        r = requests.get(u, headers=H, timeout=30, stream=True); print(u.split('/api/')[1], r.status_code, (r.text[:600] if r.status_code == 200 and 'live' not in u else ''))
    except Exception as e: print(u.split('/api/')[1], type(e).__name__)
