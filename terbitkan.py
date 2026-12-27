"""Menerbitkan versi baru: python3 terbitkan.py Petik.apk 1.0.9 "Catatan singkat" """
import glob, hashlib, json, os, shutil, sys
apk, nama, catatan = sys.argv[1:4]
isi = open(apk, "rb").read()
berkas = f"Petik-{nama}.apk"
for lama in sorted(glob.glob("Petik-*.apk"), key=os.path.getmtime)[:-1]:  # Satu versi sebelumnya disimpan.
    os.remove(lama)
shutil.copy(apk, berkas)
json.dump({"nomor": int(nama.rsplit(".", 1)[1]), "nama": nama, "catatan": catatan, "ukuran": len(isi),
           "sha256": hashlib.sha256(isi).hexdigest(), "berkas": berkas}, open("versi.json", "w"), indent=2, ensure_ascii=False)
open("README.md", "w").write(f"""# Petik

Salin, terjemahkan, dan scan teks di Android lewat satu ikon mengambang. Android 8.0 ke atas.

**[Unduh Petik {nama}](https://raw.githubusercontent.com/yylt00-dev/petik-rilis/main/{berkas})**

{catatan}

Setelah terpasang, versi berikutnya bisa dicek dan dipasang dari dalam aplikasi (Setelan, bagian Pembaruan).
""")
