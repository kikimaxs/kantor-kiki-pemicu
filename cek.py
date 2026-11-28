#!/usr/bin/env python3
"""Pemicu Kantor KikiAI (repo PUBLIK, menit GitHub gratis).

Mengecek apakah ada pesan Telegram yang tidak diambil sesi Mac/PC. Jika ada,
menyalakan workflow "Perintah Telegram" di repo privat. Tidak membaca isi pesan,
tidak menampilkan rahasia apa pun di log (log repo publik bisa dilihat orang).

Secrets: TELEGRAM_BOT_TOKEN, PEMICU_PAT (fine-grained, hanya repo kantor, izin Actions: Read and write)
"""
import json
import os
import time
import urllib.request

TOKEN = os.environ["TELEGRAM_BOT_TOKEN"].strip()
PAT = os.environ["PEMICU_PAT"].strip()
REPO = os.environ.get("REPO_KANTOR", "kikimaxs/kantor-kiki")
WF = "telegram-perintah.yml"
UA = "KantorKikiPemicu/1.0"


def tertunda():
    # getWebhookInfo tidak mengambil pesan dan tidak mengganggu sesi Mac/PC yang sedang aktif
    req = urllib.request.Request(f"https://api.telegram.org/bot{TOKEN}/getWebhookInfo", headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.load(r).get("result", {}).get("pending_update_count", 0) or 0


def gh(metode, path, data=None):
    req = urllib.request.Request(f"https://api.github.com/repos/{REPO}{path}", method=metode,
                                 data=json.dumps(data).encode() if data is not None else None,
                                 headers={"Authorization": f"Bearer {PAT}", "Accept": "application/vnd.github+json",
                                          "User-Agent": UA, "X-GitHub-Api-Version": "2022-11-28"})
    with urllib.request.urlopen(req, timeout=20) as r:
        isi = r.read()
        return json.loads(isi) if isi else {}


def main():
    if tertunda() == 0:
        print("Tidak ada pesan baru."); return
    time.sleep(75)  # beri kesempatan sesi Mac/PC mengambil pesan lebih dulu
    if tertunda() == 0:
        print("Pesan sudah diambil sesi Mac/PC."); return
    for status in ("queued", "in_progress"):
        if gh("GET", f"/actions/workflows/{WF}/runs?status={status}&per_page=1").get("total_count", 0):
            print("Perintah sedang diproses server."); return
    gh("POST", f"/actions/workflows/{WF}/dispatches", {"ref": "main"})
    print("Ada pesan — server kantor dinyalakan.")


if __name__ == "__main__":
    main()
