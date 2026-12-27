"""Menerbitkan versi baru.

python3 terbitkan.py Petik.apk 1.0.10 "Perubahan pertama" "Perubahan kedua" ...
"""
import glob, hashlib, json, os, shutil, sys
apk, nama, catatan = sys.argv[1], sys.argv[2], sys.argv[3:]
isi, nomor, berkas = open(apk, "rb").read(), int(nama.rsplit(".", 1)[1]), f"Petik-{nama}.apk"
lama = json.load(open("versi.json")) if os.path.exists("versi.json") else {}
riwayat = [r for r in lama.get("riwayat", []) if r["nomor"] != nomor]
riwayat = sorted([{"nomor": nomor, "nama": nama, "catatan": catatan}] + riwayat, key=lambda r: -r["nomor"])[:20]
simpan = {berkas, lama.get("berkas")}  # Satu versi sebelumnya disimpan.
for f in glob.glob("Petik-*.apk"):
    if f not in simpan: os.remove(f)
shutil.copy(apk, berkas)
# "catatan" di tingkat atas dibaca oleh Petik 1.0.9; versi sesudahnya memakai "riwayat".
json.dump({"nomor": nomor, "nama": nama, "catatan": "\n".join("• " + c for c in catatan), "ukuran": len(isi),
           "sha256": hashlib.sha256(isi).hexdigest(), "berkas": berkas, "riwayat": riwayat},
          open("versi.json", "w"), indent=2, ensure_ascii=False)
bagian = "\n\n".join(f"### {r['nama']}\n\n" + "\n".join("- " + c for c in r["catatan"]) for r in riwayat)
open("README.md", "w").write(f"""# Petik

Salin, terjemahkan, dan scan teks di Android lewat satu ikon mengambang. Android 8.0 ke atas.

**[Unduh Petik {nama}](https://raw.githubusercontent.com/yylt00-dev/petik-rilis/main/{berkas})**

Versi berikutnya muncul otomatis di dalam aplikasi.

## Riwayat perubahan

{bagian}
""")
