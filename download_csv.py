import os, requests

BASE_DIR = "data"
DESTS = {
    "tennis": os.path.join(BASE_DIR,"tennis"),
    "soccer": os.path.join(BASE_DIR,"soccer"),
    "basketball": os.path.join(BASE_DIR,"basketball"),
}
for d in DESTS.values():
    os.makedirs(d, exist_ok=True)

def dl_file(file_id, dest):
    url = f"https://drive.google.com/uc?export=download&id={file_id}"
    out = os.path.join(dest, file_id+".csv")
    try:
        r = requests.get(url, allow_redirects=True, timeout=60)
        r.raise_for_status()
        with open(out,"wb") as f: f.write(r.content)
        print("✅", out)
    except Exception as e:
        print("❌ Errore", file_id, e)

# Tennis links
tennis_ids = ["1HoG667ZVQPWzSvqJyZLDhlibopM3KFkW","1JXqhJCG0WbiblRRO6s-AeF2oIX9VCeX6","1vqsNvKwJdB7ubHh3oZcW17upvojuyl7i","1MD6vLt2016ZvjyYg4VSDG-IHtaPW6pFl","1dcQ09guSkmjyZxNX4jwwlysHQpfamr1y","1hW2MqS_3NfYDgc2oOFXCv6jz4H7pcFvF","1y0BPIwv4baWNmoyXT5tqzf_qFrJBya_n"]
# Soccer links
soccer_ids = ["1IwH4OWw8K7d6lA6L_yOHDv0sPWzAjB7R","1OvFQSfS818GvIrE668IceV2BxWpUwpPH","1nuA3X9RR8nmHCiIJgHtYBNXSBfh5JVpz","1Mu5mHX1iZ6DDty4yOsPBhYDBG4IV8tBo","101leVcEblRX6SIZQ9IPYt3gBftfdTfU6","1ZuKPIIPCH9aqwX80CpDb0-KGVcylYlRy","1DCElGIAfJmpKcCWU6i2vcuCPs1No5orq","1Wu9IG7QdmunqUw0duHVgCzzLlMXhSLE5","18-IzszXSMuTehzogMXzCpEtXY4MX-3y7","1rzjuCvl1FCY81BdUiFycC0doRUHtjjLR","1wEjlzWU9e_B9VVtQQTXzRP9hXu7C_4SH","1fjVYftn8Wzq5wVsgD1-9I3b1x8JsOhqK","1UjdjPAGJYZvqGchWlrb3DWbBNl_eHuxN","1c1WEcoUiGnvfs34Fs8EQQlwlHsNPnoTA","10LQ4_jPdt3NG42MGPUbrRygmMXXChRvo","1INKdlNQxnoyDuNhMIYwAe0LA1SxveDcC","109b1Cw9xPCND3gDGBHElegMp6ky5Uk_h","1Cv0zrXxbEV7pVT4tT2dMBaFwD4fKuiIT","1f9jKgs5DcvUES_9KdaYdqyCP-L-7hNdS","1MHk4DTUw2rzhCZMDFB7yCLwOc1HWHFmR","1FN39YP3RwZsrgxC7n-Jlp5C9Yv6i-Zh_","1x0nZkpMHAainZQsBgxsyjRghOgDfltIg"]
# Basket links
basket_ids = ["1jW1s1ZsMPG9nqRSv7eMncSeYxGl7zaJ1","17AbS759AvEYGqgHOZv1legV4cDi-eMfL","1pag9i3by7rLo-4uq9VV2BkuDXzQA-cf3"]

print("⬇️ Scarico CSV Tennis...")
for fid in tennis_ids:
    dl_file(fid, DESTS["tennis"])

print("⬇️ Scarico CSV Soccer...")
for fid in soccer_ids:
    dl_file(fid, DESTS["soccer"])

print("⬇️ Scarico CSV Basket...")
for fid in basket_ids:
    dl_file(fid, DESTS["basketball"])

print("🎉 Download CSV completato")
