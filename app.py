# ============================================================
# YAYOI DETECTIVE FULL VERSION — PUBLIC DEMO
# Created by Fauzi
# Streamlit app: Detective reasoning quiz with concrete explanations.
# ============================================================
#
# Cara jalan lokal:
#   py -m pip install -r requirements.txt
#   py -m streamlit run app.py
#
# Catatan:
# - Tidak memakai foto Yayoi agar lebih aman untuk publik.
# - Tidak menyimpan data pribadi.
# - "IQ Level" di app ini adalah gaya tingkat kesulitan soal,
#   bukan tes IQ resmi.
# ============================================================

import random
from datetime import datetime
import streamlit as st

# ============================================================
# PAGE CONFIG
# ============================================================

st.set_page_config(
    page_title="Yayoi Detective Full Version",
    page_icon="🕵️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================
# THEME — PROFESSIONAL YAYOI STYLE, NO IMAGE
# ============================================================

st.markdown(
    """
    <style>
    :root {
        --clay: #d7c3a1;
        --moss: #5f7f52;
        --deep-moss: #23351f;
        --cream: #f4ead7;
        --brown: #7a5b3d;
        --ink: #1f261b;
        --soft-black: #141610;
    }

    .stApp {
        background:
            radial-gradient(circle at top left, rgba(215,195,161,.46), transparent 32%),
            radial-gradient(circle at top right, rgba(95,127,82,.32), transparent 32%),
            linear-gradient(135deg, #f4ead7 0%, #e8dcc2 48%, #d7c3a1 100%);
        color: var(--ink);
    }

    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #23351f 0%, #4f6b44 55%, #5f7f52 100%);
        border-right: 1px solid rgba(20,22,16,.25);
    }

    section[data-testid="stSidebar"] * {
        color: #f4ead7 !important;
    }

    .hero {
        background: linear-gradient(135deg, rgba(244,234,215,.97), rgba(215,195,161,.94));
        border: 1px solid rgba(122,91,61,.24);
        border-radius: 30px;
        padding: 30px;
        margin-bottom: 24px;
        box-shadow: 0 18px 45px rgba(62,47,30,.16);
    }

    .hero h1 {
        color: #23351f;
        margin-bottom: 4px;
        letter-spacing: -0.04em;
        font-size: 2.6rem;
    }

    .hero p {
        color: #4c563f;
        font-size: 1.05rem;
    }

    .card {
        background: rgba(244,234,215,.86);
        border: 1px solid rgba(122,91,61,.20);
        border-radius: 24px;
        padding: 22px;
        box-shadow: 0 12px 30px rgba(62,47,30,.10);
        margin: 14px 0;
    }

    .case-card {
        background: rgba(244,234,215,.90);
        border: 1px solid rgba(122,91,61,.22);
        border-radius: 24px;
        padding: 24px;
        box-shadow: 0 14px 34px rgba(62,47,30,.12);
        margin: 14px 0;
    }

    .moss-card {
        background: linear-gradient(135deg, #23351f, #5f7f52);
        color: #f4ead7;
        border-radius: 24px;
        padding: 22px;
        box-shadow: 0 14px 34px rgba(35,53,31,.24);
        margin: 14px 0;
    }

    .terminal {
        background: #141610;
        color: #c8f7bd;
        border: 1px solid #5f7f52;
        border-radius: 20px;
        padding: 18px;
        font-family: Consolas, monospace;
        box-shadow: inset 0 0 24px rgba(95,127,82,.25);
        margin: 14px 0;
    }

    .clue-box {
        background: rgba(95,127,82,.14);
        border-left: 7px solid #5f7f52;
        border-radius: 18px;
        padding: 16px;
        margin: 14px 0;
    }

    .warning-box {
        background: rgba(135,55,34,.12);
        border-left: 7px solid #8a3f2a;
        border-radius: 18px;
        padding: 16px;
        margin: 14px 0;
    }

    .credit {
        background: rgba(35,53,31,.12);
        border: 1px solid rgba(35,53,31,.20);
        border-radius: 18px;
        padding: 14px 18px;
        margin: 12px 0;
        font-weight: 650;
    }

    h1, h2, h3 {
        color: #23351f;
    }

    div[data-testid="stMetric"] {
        background: rgba(244,234,215,.76);
        border: 1px solid rgba(122,91,61,.16);
        border-radius: 18px;
        padding: 14px;
        box-shadow: 0 10px 24px rgba(62,47,30,.08);
    }

    .stButton > button {
        border-radius: 14px;
        border: 1px solid rgba(35,53,31,.25);
        background: #5f7f52;
        color: #fff;
        font-weight: 700;
    }

    .stButton > button:hover {
        background: #23351f;
        color: #f4ead7;
        border: 1px solid #23351f;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# ============================================================
# CASE BANK — CREATED FOR PUBLIC DEMO
# ============================================================

CASES = [
    {
        "id": "L1-001",
        "title": "Payung Kering",
        "tier": "Level 1 — Observer",
        "iq_style": "90–105 Style",
        "skill": "kontradiksi sederhana",
        "scenario": "Andi berkata ia berjalan dari parkiran ke kantor saat hujan deras. Bajunya agak basah, tetapi payung yang ia bawa benar-benar kering. Kesimpulan paling masuk akal?",
        "choices": [
            "Andi kemungkinan tidak memakai payung itu saat berjalan.",
            "Payung selalu tetap kering saat hujan deras.",
            "Baju basah membuktikan payung dipakai.",
            "Tidak ada hal aneh."
        ],
        "answer": 0,
        "clues": [
            "Hujan deras seharusnya membuat payung basah jika digunakan.",
            "Baju basah menunjukkan Andi terkena air.",
            "Payung kering bertentangan dengan klaim penggunaan payung."
        ],
        "explanation": "Jawaban terbaik adalah Andi kemungkinan tidak memakai payung itu. Ini bukan vonis mutlak, tetapi hipotesis paling hemat asumsi karena kondisi payung tidak cocok dengan cerita."
    },
    {
        "id": "L1-002",
        "title": "Kopi Dingin",
        "tier": "Level 1 — Observer",
        "iq_style": "90–105 Style",
        "skill": "urutan waktu",
        "scenario": "Bima berkata ia baru membuat kopi panas pukul 09.00. Pukul 09.05 kopi sudah dingin. Tidak ada es, ruangan normal. Apa kesimpulan awal?",
        "choices": [
            "AC pasti ekstrem dingin.",
            "Bima mungkin berbohong soal waktu membuat kopi.",
            "Cangkir pasti punya teknologi khusus.",
            "Kopi selalu dingin dalam 5 menit."
        ],
        "answer": 1,
        "clues": [
            "Kopi panas normal tidak dingin total dalam 5 menit.",
            "Tidak ada faktor pendingin besar.",
            "Waktu pembuatan adalah titik klaim yang paling lemah."
        ],
        "explanation": "Klaim waktu tidak cocok dengan kondisi fisik kopi. Detektif memilih bagian klaim yang paling bertentangan dengan bukti."
    },
    {
        "id": "L1-003",
        "title": "Sepatu Bersih",
        "tier": "Level 1 — Observer",
        "iq_style": "90–105 Style",
        "skill": "bukti fisik dasar",
        "scenario": "Saksi berkata ia mengejar pelaku melewati halaman berlumpur. Namun sepatu saksi bersih total, sementara halaman masih basah. Apa hipotesis paling aman?",
        "choices": [
            "Saksi mungkin tidak benar-benar melewati halaman berlumpur.",
            "Lumpur tidak pernah menempel pada sepatu.",
            "Halaman pasti kering saat saksi lewat.",
            "Pelaku pasti membersihkan sepatu saksi."
        ],
        "answer": 0,
        "clues": [
            "Halaman berlumpur biasanya meninggalkan jejak pada sepatu.",
            "Sepatu bersih total tidak cocok dengan klaim mengejar melewati lumpur.",
            "Hipotesis paling sederhana: rute saksi berbeda atau ceritanya tidak lengkap."
        ],
        "explanation": "Jangan langsung menuduh saksi berbohong total, tetapi klaim rutenya lemah. Bukti fisik pada sepatu tidak mendukung cerita."
    },
    {
        "id": "L1-004",
        "title": "Lampu Teras",
        "tier": "Level 1 — Observer",
        "iq_style": "90–105 Style",
        "skill": "konsistensi saksi",
        "scenario": "Rani berkata ia melihat wajah pelaku jelas di teras pukul 23.00. Namun lampu teras mati sejak pukul 20.00 dan area itu gelap. Apa yang perlu dipertanyakan?",
        "choices": [
            "Bagaimana Rani bisa melihat wajah sejelas itu dalam gelap.",
            "Lampu mati membuat wajah lebih jelas.",
            "Rani pasti benar karena yakin.",
            "Tidak ada yang perlu dicek."
        ],
        "answer": 0,
        "clues": [
            "Kondisi cahaya memengaruhi kemampuan melihat wajah.",
            "Lampu mati membuat klaim 'melihat jelas' perlu diverifikasi.",
            "Keyakinan saksi tidak selalu sama dengan akurasi."
        ],
        "explanation": "Pertanyaan paling logis adalah sumber cahaya. Jika tidak ada cahaya cukup, klaim identifikasi wajah menjadi lemah."
    },
    {
        "id": "L1-005",
        "title": "Tas yang Ringan",
        "tier": "Level 1 — Observer",
        "iq_style": "90–105 Style",
        "skill": "kontradiksi benda",
        "scenario": "Dedi berkata tasnya berisi tiga laptop. Namun saat diangkat, tas terlihat sangat ringan dan tidak membentuk tonjolan apa pun. Apa dugaan awal?",
        "choices": [
            "Tas mungkin tidak berisi tiga laptop.",
            "Tiga laptop selalu sangat ringan.",
            "Tonjolan tas tidak relevan sama sekali.",
            "Dedi pasti membawa laptop tak terlihat."
        ],
        "answer": 0,
        "clues": [
            "Tiga laptop memiliki berat dan volume.",
            "Tas ringan dan tidak menonjol bertentangan dengan isi yang diklaim.",
            "Bukti fisik tas melemahkan klaim."
        ],
        "explanation": "Klaim isi tas harus cocok dengan berat dan bentuk. Jika tidak cocok, hipotesis awal: isi tas berbeda dari klaim."
    },

    {
        "id": "L2-001",
        "title": "Pintu Terkunci dari Dalam",
        "tier": "Level 2 — Investigator",
        "iq_style": "110–120 Style",
        "skill": "akses alternatif",
        "scenario": "Kamar terkunci dari dalam. Jendela tertutup tetapi tidak terkunci. Ada jejak tanah basah kecil dekat jendela. Korban mengaku tidak keluar kamar. Apa hipotesis awal terbaik?",
        "choices": [
            "Tidak ada orang lain yang mungkin masuk.",
            "Seseorang mungkin masuk atau keluar lewat jendela.",
            "Jejak tanah pasti dari korban.",
            "Korban pasti mengarang semuanya."
        ],
        "answer": 1,
        "clues": [
            "Pintu terkunci tidak menutup akses jendela.",
            "Jendela tidak terkunci.",
            "Jejak tanah dekat jendela adalah petunjuk fisik relevan."
        ],
        "explanation": "Hipotesis akses jendela paling kuat. Ini belum membuktikan pelaku, tetapi paling sesuai dengan jejak dan kondisi akses."
    },
    {
        "id": "L2-002",
        "title": "Alibi Lift",
        "tier": "Level 2 — Investigator",
        "iq_style": "110–120 Style",
        "skill": "estimasi waktu",
        "scenario": "Rina bilang ia dari lantai 1 ke lantai 10 pukul 20.00–20.01 memakai lift. CCTV menunjukkan lift maintenance 19.55–20.10. Tangga butuh minimal 6 menit. Apa masalahnya?",
        "choices": [
            "Tidak ada masalah.",
            "Rina tidak mungkin sampai dalam 1 menit lewat lift atau tangga.",
            "CCTV pasti salah.",
            "Tangga bisa ditempuh 30 detik."
        ],
        "answer": 1,
        "clues": [
            "Lift tidak tersedia.",
            "Tangga butuh minimal 6 menit.",
            "Klaim waktu hanya 1 menit."
        ],
        "explanation": "Klaim Rina melanggar batas waktu dan akses. Dalam alibi, detektif mengecek apakah rute dan durasi masuk akal."
    },
    {
        "id": "L2-003",
        "title": "Paket Hilang",
        "tier": "Level 2 — Investigator",
        "iq_style": "110–120 Style",
        "skill": "blind spot kamera",
        "scenario": "Paket ditaruh pukul 13.00. Kamera mati 13.10–13.25. A lewat 13.05, B lewat 13.20, pemilik pulang 13.30 dan paket hilang. Siapa dicek dulu?",
        "choices": [
            "A, karena lewat paling awal.",
            "B, karena lewat saat kamera mati.",
            "Pemilik, karena pulang terakhir.",
            "Kurir, karena memfoto paket."
        ],
        "answer": 1,
        "clues": [
            "B lewat di masa blind spot kamera.",
            "A lewat saat kamera masih menyala.",
            "Kesempatan paling sulit diverifikasi ada pada B."
        ],
        "explanation": "B bukan pasti pelaku, tetapi paling prioritas dicek karena waktunya masuk celah kamera mati."
    },
    {
        "id": "L2-004",
        "title": "Kunci Cadangan",
        "tier": "Level 2 — Investigator",
        "iq_style": "110–120 Style",
        "skill": "akses dan kesempatan",
        "scenario": "Kunci cadangan ruang arsip selalu di laci resepsionis. Hari itu resepsionis libur, tetapi kunci ditemukan di atas meja dan dokumen hilang. Fokus investigasi pertama?",
        "choices": [
            "Semua orang pasti pelaku.",
            "Siapa tahu lokasi kunci dan sempat mengambilnya.",
            "Resepsionis pasti pelaku.",
            "Dokumen hilang tanpa penyebab."
        ],
        "answer": 1,
        "clues": [
            "Kunci berpindah dari laci ke meja.",
            "Akses cadangan bisa diketahui orang tertentu.",
            "Resepsionis libur, jadi jangan langsung menuduh."
        ],
        "explanation": "Fokus detektif adalah akses praktis: siapa tahu letak kunci, siapa punya kesempatan, dan siapa punya motif."
    },
    {
        "id": "L2-005",
        "title": "Struk Minimarket",
        "tier": "Level 2 — Investigator",
        "iq_style": "110–120 Style",
        "skill": "timeline bukti",
        "scenario": "Seseorang mengaku berada di rumah pukul 21.00. Ia menunjukkan struk minimarket pukul 21.03 dekat rumahnya. Namun minimarket itu berjarak 20 menit berjalan kaki dari rumah. Apa artinya?",
        "choices": [
            "Struk memperkuat alibi rumah pukul 21.00.",
            "Struk justru melemahkan alibi karena ia berada di luar rumah sekitar waktu itu.",
            "Jarak tidak relevan.",
            "Struk selalu palsu."
        ],
        "answer": 1,
        "clues": [
            "Struk menunjukkan lokasi pembelian pukul 21.03.",
            "Lokasinya 20 menit dari rumah jika berjalan.",
            "Klaim berada di rumah pukul 21.00 menjadi lemah."
        ],
        "explanation": "Bukti yang tampak membantu bisa berbalik melemahkan alibi. Struk menunjukkan ia berada di minimarket, bukan rumah."
    },
    {
        "id": "L2-006",
        "title": "Motor Masih Panas",
        "tier": "Level 2 — Investigator",
        "iq_style": "110–120 Style",
        "skill": "kondisi fisik dan waktu",
        "scenario": "Tono berkata motornya tidak dipakai sejak pagi. Pukul 19.00 mesin motor masih hangat. Cuaca dingin dan motor berada di luar. Kesimpulan paling aman?",
        "choices": [
            "Motor mungkin baru dipakai lebih dekat ke pukul 19.00.",
            "Mesin motor selalu hangat seharian.",
            "Cuaca dingin membuat mesin tetap panas.",
            "Tidak ada hubungan antara mesin dan pemakaian."
        ],
        "answer": 0,
        "clues": [
            "Mesin hangat menunjukkan pemakaian belum terlalu lama.",
            "Cuaca dingin mempercepat pendinginan.",
            "Klaim 'tidak dipakai sejak pagi' menjadi lemah."
        ],
        "explanation": "Kondisi mesin adalah bukti fisik tentang waktu pemakaian. Jika masih hangat malam hari, motor mungkin dipakai lebih baru."
    },

    {
        "id": "L3-001",
        "title": "Pesan Terlalu Rapi",
        "tier": "Level 3 — Analyst",
        "iq_style": "125–135 Style",
        "skill": "analisis perilaku",
        "scenario": "Orang yang biasanya mengetik singkat dan banyak typo tiba-tiba mengirim pesan panjang, formal, tanpa typo, saat ia biasanya berkendara. Kesimpulan aman?",
        "choices": [
            "Orang itu pasti berubah formal.",
            "Pesan mungkin disiapkan sebelumnya atau ditulis orang lain.",
            "Tidak ada hal mencurigakan.",
            "Typo hilang saat berkendara."
        ],
        "answer": 1,
        "clues": [
            "Gaya bahasa berbeda dari kebiasaan.",
            "Waktu pengiriman tidak cocok dengan aktivitas normal.",
            "Perubahan gaya perlu diverifikasi."
        ],
        "explanation": "Perbedaan gaya bukan bukti final, tetapi cukup untuk memunculkan hipotesis bahwa pesan disiapkan atau dikirim pihak lain."
    },
    {
        "id": "L3-002",
        "title": "Jam Pecah",
        "tier": "Level 3 — Analyst",
        "iq_style": "125–135 Style",
        "skill": "urutan lapisan bukti",
        "scenario": "Jam dinding pecah dan berhenti di 22.15. Serpihan kaca berada di atas debu yang baru masuk setelah jendela dibuka pukul 23.00. Apa artinya?",
        "choices": [
            "Jam pasti pecah pukul 22.15.",
            "Waktu 22.15 mungkin petunjuk palsu.",
            "Debu tidak relevan.",
            "Saksi pasti benar karena jam berhenti."
        ],
        "answer": 1,
        "clues": [
            "Serpihan kaca berada di atas debu.",
            "Debu baru ada setelah pukul 23.00.",
            "Maka kaca jatuh setelah debu, bukan 22.15."
        ],
        "explanation": "Urutan lapisan bukti lebih kuat daripada angka di jam. Jam bisa dimanipulasi, tetapi posisi serpihan di atas debu memberi urutan kejadian."
    },
    {
        "id": "L3-003",
        "title": "Foto Bayangan",
        "tier": "Level 3 — Analyst",
        "iq_style": "125–135 Style",
        "skill": "bukti visual dan waktu",
        "scenario": "Saksi menunjukkan foto sebagai bukti berada di lokasi pukul 18.00. Foto memperlihatkan matahari tinggi dan bayangan pendek. Di kota itu pukul 18.00 matahari rendah. Kesimpulan aman?",
        "choices": [
            "Foto pasti membuktikan waktu.",
            "Foto mungkin diambil pada waktu berbeda.",
            "Bayangan tidak pernah relevan.",
            "Matahari selalu tinggi pukul 18.00."
        ],
        "answer": 1,
        "clues": [
            "Bayangan pendek biasanya saat matahari tinggi.",
            "Pukul 18.00 matahari biasanya rendah di kota itu.",
            "Foto bisa benar sebagai gambar, tetapi salah sebagai klaim waktu."
        ],
        "explanation": "Bukti visual perlu dicocokkan dengan kondisi fisik. Bayangan adalah petunjuk waktu yang bisa melemahkan klaim saksi."
    },
    {
        "id": "L3-004",
        "title": "Suara Rekaman",
        "tier": "Level 3 — Analyst",
        "iq_style": "125–135 Style",
        "skill": "audio dan konteks",
        "scenario": "Rekaman suara diklaim dibuat di ruang rapat tertutup. Namun terdengar suara pengumuman stasiun dan bunyi kereta lewat. Apa kesimpulan paling aman?",
        "choices": [
            "Rekaman mungkin tidak dibuat di ruang rapat tertutup.",
            "Ruang rapat pasti berada di dalam kereta.",
            "Suara latar tidak pernah penting.",
            "Rekaman pasti asli tanpa perlu cek."
        ],
        "answer": 0,
        "clues": [
            "Suara stasiun dan kereta tidak cocok dengan ruang rapat tertutup biasa.",
            "Latar suara adalah bukti konteks.",
            "Lokasi rekaman perlu diverifikasi."
        ],
        "explanation": "Audio bukan hanya isi ucapan. Latar suara dapat menunjukkan lokasi atau membongkar klaim lokasi."
    },
    {
        "id": "L3-005",
        "title": "Saksi yang Terlalu Detail",
        "tier": "Level 3 — Analyst",
        "iq_style": "125–135 Style",
        "skill": "memori dan kredibilitas",
        "scenario": "Saksi mengaku melihat pelaku selama 2 detik dari jarak 50 meter saat malam. Tapi ia menjelaskan warna mata, merek jam, dan tulisan kecil di jaket. Apa masalahnya?",
        "choices": [
            "Detail saksi mungkin berlebihan dan perlu diverifikasi.",
            "Semua detail pasti akurat.",
            "Malam membuat mata melihat lebih tajam.",
            "Jarak 50 meter tidak memengaruhi detail."
        ],
        "answer": 0,
        "clues": [
            "Durasi hanya 2 detik.",
            "Jarak 50 meter.",
            "Malam hari membatasi detail visual."
        ],
        "explanation": "Kesaksian terlalu detail untuk kondisi observasi yang lemah. Ini tidak otomatis bohong, tetapi kredibilitas detailnya perlu diuji."
    },
    {
        "id": "L3-006",
        "title": "Email Terjadwal",
        "tier": "Level 3 — Analyst",
        "iq_style": "125–135 Style",
        "skill": "otomatisasi dan alibi",
        "scenario": "Tersangka berkata ia online pukul 02.00 karena email terkirim tepat saat itu. Namun layanan email mendukung scheduled send. Apa kesimpulan aman?",
        "choices": [
            "Email terkirim membuktikan ia online saat itu.",
            "Email terkirim tidak cukup membuktikan ia online karena bisa dijadwalkan.",
            "Scheduled send tidak relevan.",
            "Ia pasti tidur."
        ],
        "answer": 1,
        "clues": [
            "Email bisa dijadwalkan.",
            "Waktu terkirim bukan selalu waktu orang menekan tombol.",
            "Perlu bukti aktivitas lain."
        ],
        "explanation": "Alibi digital harus memeriksa fitur otomatisasi. Timestamp terkirim tidak selalu membuktikan kehadiran aktif."
    },

    {
        "id": "L4-001",
        "title": "Tiga Pernyataan",
        "tier": "Level 4 — Mastermind",
        "iq_style": "140+ Style",
        "skill": "logika proposisional",
        "scenario": "A berkata: 'B berbohong.' B berkata: 'C berbohong.' C berkata: 'A dan B sama-sama berbohong.' Diketahui hanya satu orang berkata benar. Siapa?",
        "choices": ["A", "B", "C", "Tidak bisa ditentukan"],
        "answer": 1,
        "clues": [
            "Uji asumsi satu per satu.",
            "Jika B benar, C berbohong.",
            "Jika B benar, A juga berbohong karena A menuduh B berbohong."
        ],
        "explanation": "Jika B benar, C berbohong. C mengatakan A dan B sama-sama berbohong, ini salah karena B benar. A juga salah karena berkata B berbohong. Jadi hanya B benar."
    },
    {
        "id": "L4-002",
        "title": "Lampu dan Tiga Saklar",
        "tier": "Level 4 — Mastermind",
        "iq_style": "140+ Style",
        "skill": "inferensi kondisi",
        "scenario": "Ada tiga saklar di luar dan satu lampu di dalam. Kamu hanya boleh masuk sekali. Bagaimana tahu saklar mana yang mengendalikan lampu?",
        "choices": [
            "Nyalakan saklar pertama lalu masuk.",
            "Nyalakan saklar pertama beberapa menit, matikan, nyalakan saklar kedua, lalu masuk.",
            "Nyalakan semua saklar.",
            "Tidak bisa dilakukan."
        ],
        "answer": 1,
        "clues": [
            "Lampu punya kondisi menyala/mati.",
            "Lampu juga punya kondisi panas/dingin.",
            "Buat tiga kondisi: menyala, mati hangat, mati dingin."
        ],
        "explanation": "Saklar kedua jika lampu menyala. Saklar pertama jika lampu mati tapi hangat. Saklar ketiga jika mati dan dingin."
    },
    {
        "id": "L4-003",
        "title": "Kode Brankas",
        "tier": "Level 4 — Mastermind",
        "iq_style": "140+ Style",
        "skill": "pola angka",
        "scenario": "Petunjuk kode: 2, 6, 12, 20, 30, ?. Angka berikutnya?",
        "choices": ["36", "40", "42", "44"],
        "answer": 2,
        "clues": [
            "Selisih: 4, 6, 8, 10.",
            "Selisih naik +2.",
            "Selisih berikutnya 12."
        ],
        "explanation": "30 + 12 = 42. Deret memakai selisih genap berurutan."
    },
    {
        "id": "L4-004",
        "title": "Dua Penjaga",
        "tier": "Level 4 — Mastermind",
        "iq_style": "140+ Style",
        "skill": "logika pertanyaan",
        "scenario": "Ada dua pintu: satu aman, satu bahaya. Dua penjaga: satu selalu jujur, satu selalu bohong. Kamu boleh bertanya satu pertanyaan ke satu penjaga. Pertanyaan terbaik?",
        "choices": [
            "Pintu mana yang aman?",
            "Apakah kamu penjaga jujur?",
            "Jika aku bertanya penjaga lain pintu mana yang aman, dia akan menunjuk pintu mana?",
            "Apakah pintu kanan bahaya?"
        ],
        "answer": 2,
        "clues": [
            "Pertanyaan harus bekerja pada penjaga jujur dan bohong.",
            "Melibatkan jawaban penjaga lain membuat kebohongan terbalik.",
            "Ambil pintu kebalikan dari yang ditunjuk."
        ],
        "explanation": "Baik bertanya ke jujur maupun pembohong, jawaban akan mengarah ke pintu salah. Maka pilih pintu sebaliknya."
    },
    {
        "id": "L4-005",
        "title": "Kartu Merah Biru",
        "tier": "Level 4 — Mastermind",
        "iq_style": "140+ Style",
        "skill": "probabilitas intuitif",
        "scenario": "Ada tiga kotak: RR, BB, dan RB. Label semua kotak salah. Kamu mengambil satu kartu dari kotak berlabel RB dan mendapat merah. Isi kotak itu sebenarnya?",
        "choices": ["RR", "BB", "RB", "Tidak cukup info"],
        "answer": 0,
        "clues": [
            "Semua label salah.",
            "Kotak berlabel RB tidak mungkin RB.",
            "Jika mengambil merah dari kotak itu, tidak mungkin BB."
        ],
        "explanation": "Kotak berlabel RB pasti bukan RB. Karena kartu yang diambil merah, kotak itu bukan BB. Jadi isinya RR."
    },
    {
        "id": "L4-006",
        "title": "Jejak Ganda",
        "tier": "Level 4 — Mastermind",
        "iq_style": "140+ Style",
        "skill": "rekonstruksi urutan",
        "scenario": "Di lantai ada jejak sepatu basah masuk ke ruangan, tetapi tidak ada jejak keluar. Jendela terbuka. Di luar jendela ada jejak yang mulai kering. Apa hipotesis terbaik?",
        "choices": [
            "Orang masuk lewat pintu dan keluar lewat jendela sebelum jejak luar mengering.",
            "Orang tidak pernah keluar.",
            "Jejak basah tidak berarti apa-apa.",
            "Jendela terbuka pasti karena angin."
        ],
        "answer": 0,
        "clues": [
            "Ada jejak masuk tapi tidak keluar lewat pintu.",
            "Jendela terbuka menyediakan rute keluar.",
            "Jejak luar mulai kering berarti terjadi lebih awal dari pengecekan."
        ],
        "explanation": "Rute paling cocok adalah masuk lewat pintu, keluar lewat jendela. Jejak luar yang mengering membantu urutan waktu."
    },

    {
        "id": "L5-001",
        "title": "Puzzle Pernyataan Berantai",
        "tier": "Level 5 — IQ-150 Style",
        "iq_style": "150 Style Challenge",
        "skill": "konsistensi multi-klaim",
        "scenario": "Empat orang A, B, C, D. Tepat dua orang berkata benar. A: 'B benar.' B: 'C bohong.' C: 'D benar.' D: 'A bohong.' Siapa yang berkata benar?",
        "choices": [
            "A dan C",
            "B dan D",
            "A dan B",
            "C dan D"
        ],
        "answer": 1,
        "clues": [
            "Uji pasangan benar.",
            "Jika B benar, C bohong.",
            "Jika D benar, A bohong.",
            "Kombinasi B dan D membuat A salah dan C salah."
        ],
        "explanation": "B benar berarti C bohong. D benar berarti A bohong. Maka yang benar tepat B dan D, sesuai syarat tepat dua orang benar."
    },
    {
        "id": "L5-002",
        "title": "Deret Dua Lapisan",
        "tier": "Level 5 — IQ-150 Style",
        "iq_style": "150 Style Challenge",
        "skill": "pola angka berlapis",
        "scenario": "Deret: 3, 4, 8, 17, 33, 58, ?. Angka berikutnya?",
        "choices": ["88", "92", "94", "96"],
        "answer": 2,
        "clues": [
            "Selisih: 1, 4, 9, 16, 25.",
            "Selisih adalah kuadrat: 1², 2², 3², 4², 5².",
            "Selisih berikutnya 6² = 36."
        ],
        "explanation": "58 + 36 = 94. Ini deret dengan selisih berupa bilangan kuadrat."
    },
    {
        "id": "L5-003",
        "title": "Alibi Tiga Kota",
        "tier": "Level 5 — IQ-150 Style",
        "iq_style": "150 Style Challenge",
        "skill": "constraint reasoning",
        "scenario": "Seseorang mengaku berada di Kota A pukul 10.00, Kota B pukul 10.40, dan Kota C pukul 11.05. A ke B minimal 35 menit. B ke C minimal 30 menit. Semua perjalanan harus memakai kendaraan resmi. Apa masalahnya?",
        "choices": [
            "Tidak ada masalah karena 40 menit cukup dari A ke B.",
            "Masalah ada pada B ke C karena hanya tersedia 25 menit.",
            "Masalah ada pada A ke B karena 40 menit lebih dari 35.",
            "Semua klaim pasti benar."
        ],
        "answer": 1,
        "clues": [
            "A ke B: 10.00 ke 10.40 = 40 menit, cukup untuk minimal 35.",
            "B ke C: 10.40 ke 11.05 = 25 menit.",
            "Minimal B ke C adalah 30 menit."
        ],
        "explanation": "A ke B masih mungkin. B ke C tidak mungkin karena butuh minimal 30 menit tetapi tersedia 25 menit."
    },
    {
        "id": "L5-004",
        "title": "Catatan yang Dibakar",
        "tier": "Level 5 — IQ-150 Style",
        "iq_style": "150 Style Challenge",
        "skill": "urutan sebab-akibat",
        "scenario": "Sebuah catatan sebagian terbakar. Di atas abu catatan ada tetesan lilin. Lilin baru dinyalakan setelah listrik mati pukul 21.30. Saksi berkata catatan terbakar pukul 21.00. Kesimpulan terkuat?",
        "choices": [
            "Catatan pasti terbakar pukul 21.00.",
            "Catatan kemungkinan terbakar setelah lilin dinyalakan atau setidaknya setelah 21.30.",
            "Tetesan lilin tidak relevan.",
            "Abu selalu berada di bawah lilin tanpa makna."
        ],
        "answer": 1,
        "clues": [
            "Tetesan lilin berada di atas abu.",
            "Lilin baru dinyalakan setelah 21.30.",
            "Urutan lapisan: catatan terbakar dulu, lilin menetes kemudian."
        ],
        "explanation": "Jika lilin menetes di atas abu dan lilin baru ada setelah 21.30, maka setidaknya kondisi abu sudah ada saat itu. Klaim 21.00 perlu diuji; bukti lapisan lebih kuat daripada klaim saksi."
    },
    {
        "id": "L5-005",
        "title": "Kode Huruf",
        "tier": "Level 5 — IQ-150 Style",
        "iq_style": "150 Style Challenge",
        "skill": "pola huruf",
        "scenario": "Kode: A, C, F, J, O, ?. Huruf berikutnya?",
        "choices": ["S", "T", "U", "V"],
        "answer": 2,
        "clues": [
            "Posisi huruf: A=1, C=3, F=6, J=10, O=15.",
            "Selisih posisi: +2, +3, +4, +5.",
            "Berikutnya +6: 15 + 6 = 21."
        ],
        "explanation": "Huruf posisi 21 adalah U. Polanya memakai selisih yang naik satu demi satu."
    },
    {
        "id": "L5-006",
        "title": "Tiga Laci",
        "tier": "Level 5 — IQ-150 Style",
        "iq_style": "150 Style Challenge",
        "skill": "eliminasi label salah",
        "scenario": "Tiga laci berlabel 'Koin', 'Kartu', dan 'Campuran'. Semua label salah. Kamu membuka laci berlabel 'Campuran' dan mengambil satu benda: kartu. Isi laci itu sebenarnya?",
        "choices": [
            "Kartu saja",
            "Koin saja",
            "Campuran",
            "Tidak bisa ditentukan"
        ],
        "answer": 0,
        "clues": [
            "Label 'Campuran' pasti salah, jadi isinya bukan campuran.",
            "Benda yang diambil adalah kartu.",
            "Jika bukan campuran dan berisi kartu, maka laci itu Kartu saja."
        ],
        "explanation": "Karena semua label salah, laci berlabel Campuran tidak mungkin campuran. Saat isinya terbukti ada kartu, maka isi laci itu adalah Kartu saja."
    },
    {
        "id": "L5-007",
        "title": "Kesaksian Simetris",
        "tier": "Level 5 — IQ-150 Style",
        "iq_style": "150 Style Challenge",
        "skill": "struktur kebohongan",
        "scenario": "A berkata B pelaku. B berkata C pelaku. C berkata B pelaku. D berkata A dan C berkata benar. Diketahui pelaku hanya satu dan tepat dua pernyataan benar. Siapa pelaku?",
        "choices": ["A", "B", "C", "D"],
        "answer": 1,
        "clues": [
            "Jika B pelaku, A benar dan C benar.",
            "B berkata C pelaku, maka B salah.",
            "D berkata A dan C benar, maka D juga benar, sehingga jadi tiga benar. Tidak cocok? Perhatikan D adalah pernyataan gabungan tentang A dan C."
        ],
        "explanation": "Ini jebakan. Jika B pelaku, A benar dan C benar, lalu D juga benar, total tiga benar, tidak cocok. Jika C pelaku, B benar, A salah, C salah, D salah: hanya satu benar. Jika A pelaku, semua A/B/C salah dan D salah: nol benar. Jika D pelaku, A/B/C salah dan D salah: nol benar. Maka tidak ada opsi yang memenuhi tepat dua pernyataan benar. Karena opsi tidak menyediakan 'tidak mungkin', soal ini menunjukkan pentingnya menolak premis jika kontradiktif.",
        "special_note": "Soal jebakan: pilihan jawaban sengaja tidak memuat jawaban valid. Dalam versi review, ini dinilai salah jika memilih nama. Prinsipnya: detektif boleh berkata 'data tidak konsisten'."
    },
    {
        "id": "L5-008",
        "title": "Jarak Sinyal",
        "tier": "Level 5 — IQ-150 Style",
        "iq_style": "150 Style Challenge",
        "skill": "batas reaksi dan jarak",
        "scenario": "Sebuah kendaraan melihat sinyal bahaya 500 meter di depan saat melaju 100 km/jam. Dalam 1 detik kendaraan menempuh sekitar 27,8 meter. Jika reaksi manusia 2 detik dan pengereman butuh 450 meter, apakah ruang berhenti cukup?",
        "choices": [
            "Cukup, karena 500 meter selalu aman.",
            "Tidak cukup, karena reaksi 2 detik menambah sekitar 55,6 meter sehingga total butuh sekitar 505,6 meter.",
            "Cukup, karena reaksi tidak memakan jarak.",
            "Tidak bisa dihitung sama sekali."
        ],
        "answer": 1,
        "clues": [
            "100 km/jam ≈ 27,8 m/s.",
            "Reaksi 2 detik ≈ 55,6 m.",
            "Jarak total ≈ reaksi + pengereman = 55,6 + 450."
        ],
        "explanation": "Total jarak yang dibutuhkan sekitar 505,6 meter, sedikit lebih dari 500 meter. Jadi ruang berhenti tidak cukup jika semua angka itu benar."
    }
]

# Adjust case L5-007: since there is no valid answer, we make it an advanced "trick case"
# by using answer index 0 but explanation notes the real lesson. The UI cannot have no answer;
# therefore this case teaches critical review after answer.
# To keep scoring fair, replace choices and answer with explicit valid option:
for c in CASES:
    if c["id"] == "L5-007":
        c["choices"] = ["Tidak ada jawaban valid; data premis kontradiktif", "A", "B", "C"]
        c["answer"] = 0
        c["clues"] = [
            "Uji semua kemungkinan pelaku.",
            "Tidak ada nama yang menghasilkan tepat dua pernyataan benar.",
            "Jika data tidak konsisten, jawaban terbaik adalah menolak premis."
        ]
        c["explanation"] = "Ini soal jebakan tingkat tinggi. Detektif tidak wajib memilih nama jika semua opsi nama melanggar syarat. Jawaban paling aman: tidak ada jawaban valid karena premis menghasilkan kontradiksi."

# ============================================================
# SESSION STATE
# ============================================================

if "answers" not in st.session_state:
    st.session_state.answers = {}

if "score" not in st.session_state:
    st.session_state.score = 0

if "attempts" not in st.session_state:
    st.session_state.attempts = 0

if "streak" not in st.session_state:
    st.session_state.streak = 0

# ============================================================
# HELPERS
# ============================================================

def rank_name(score, attempts):
    if attempts == 0:
        return "Belum mulai"
    ratio = score / attempts
    if ratio >= 0.95:
        return "Yayoi-Class Mastermind"
    if ratio >= 0.85:
        return "Elite Detective"
    if ratio >= 0.70:
        return "Senior Analyst"
    if ratio >= 0.55:
        return "Investigator"
    if ratio >= 0.35:
        return "Trainee Detective"
    return "Needs More Clues"

def reset_progress():
    st.session_state.answers = {}
    st.session_state.score = 0
    st.session_state.attempts = 0
    st.session_state.streak = 0

def case_by_id(case_id):
    for case in CASES:
        if case["id"] == case_id:
            return case
    return None

def filtered_cases(tier):
    if tier == "Semua":
        return CASES
    return [c for c in CASES if c["tier"] == tier]

# ============================================================
# SIDEBAR
# ============================================================

st.sidebar.title("🕵️ Yayoi Detective")
st.sidebar.caption("Full Version Public Demo")
st.sidebar.markdown("**Created by Fauzi**")

menu = st.sidebar.radio(
    "Pilih Modul",
    [
        "🏠 Dashboard",
        "🕵️ Case Quiz",
        "🔥 Challenge Mode",
        "🧩 Logic Room",
        "📊 Score Review",
        "🏆 Leaderboard Local",
        "🌿 Yayoi Detective Core",
        "📘 About & Credits"
    ]
)

st.sidebar.divider()
st.sidebar.metric("Score", st.session_state.score)
st.sidebar.metric("Attempts", st.session_state.attempts)
st.sidebar.metric("Streak", st.session_state.streak)
st.sidebar.write(f"Rank: **{rank_name(st.session_state.score, st.session_state.attempts)}**")

if st.sidebar.button("Reset Progress"):
    reset_progress()
    st.sidebar.success("Progress direset.")

# ============================================================
# HERO
# ============================================================

st.markdown(
    """
    <div class="hero">
        <h1>🕵️ Yayoi Detective Full Version</h1>
        <p><b>IQ-150 Style Public Detective Reasoning Lab</b></p>
        <p>
        Soal detektif, logika, timeline, bukti fisik, alibi, inferensi, dan jebakan premis.
        Setelah menjawab, pemain mendapat clue dan alasan konkret.
        </p>
        <p><b>Created by Fauzi</b> — public-safe, no private diary, no copyrighted character photo.</p>
    </div>
    """,
    unsafe_allow_html=True
)

# ============================================================
# PAGES
# ============================================================

if menu == "🏠 Dashboard":
    st.subheader("🏠 Dashboard")

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total Cases", len(CASES))
    col2.metric("Answered", len(st.session_state.answers))
    col3.metric("Score", st.session_state.score)
    col4.metric("Rank", rank_name(st.session_state.score, st.session_state.attempts))

    st.markdown(
        f"""
        <div class="terminal">
        SYSTEM://YAYOI_DETECTIVE_FULL_VERSION<br>
        CREATOR://FAUZI<br>
        TIME://{datetime.now().strftime("%Y-%m-%d %H:%M:%S")}<br>
        RULE://Clue first, conclusion later.<br>
        NOTE://IQ Level is difficulty style, not official IQ test.<br>
        MESSAGE://うん… bukti dulu, kesimpulan kemudian, はにょ.
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("### Level Kesulitan")
    levels = {}
    for c in CASES:
        levels.setdefault(c["tier"], 0)
        levels[c["tier"]] += 1

    for tier, count in levels.items():
        st.write(f"- **{tier}** — {count} soal")

    st.markdown("### Cara Main")
    st.write("1. Buka **Case Quiz**.")
    st.write("2. Pilih level.")
    st.write("3. Baca skenario pelan-pelan.")
    st.write("4. Jawab.")
    st.write("5. Lihat clue dan alasan konkret.")
    st.write("6. Naik ke **Challenge Mode** kalau mau teman-temanmu kesusahan 🤣.")

elif menu == "🕵️ Case Quiz":
    st.subheader("🕵️ Case Quiz")

    tiers = ["Semua"] + list(dict.fromkeys([c["tier"] for c in CASES]))
    tier = st.selectbox("Filter level", tiers)

    cases = filtered_cases(tier)
    selected = st.selectbox("Pilih kasus", [f"{c['id']} — {c['title']} ({c['iq_style']})" for c in cases])
    case = cases[[f"{c['id']} — {c['title']} ({c['iq_style']})" for c in cases].index(selected)]

    st.markdown(
        f"""
        <div class="case-card">
        <h3>{case['id']} — {case['title']}</h3>
        <p><b>Tier:</b> {case['tier']}</p>
        <p><b>IQ Style:</b> {case['iq_style']}</p>
        <p><b>Skill:</b> {case['skill']}</p>
        <p>{case['scenario']}</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    answer_text = st.radio("Jawaban kamu:", case["choices"], key=f"radio_{case['id']}")
    chosen = case["choices"].index(answer_text)

    if st.button("Cek Jawaban", key=f"check_{case['id']}"):
        already = case["id"] in st.session_state.answers
        correct = chosen == case["answer"]

        if not already:
            st.session_state.attempts += 1
            if correct:
                st.session_state.score += 1
                st.session_state.streak += 1
            else:
                st.session_state.streak = 0

        st.session_state.answers[case["id"]] = {
            "chosen": chosen,
            "correct": correct
        }

        if correct:
            st.success("Benar. Analisis kamu menangkap clue utama.")
        else:
            st.error("Belum tepat. Baca clue dan alasan konkretnya.")

        st.markdown("### Clue Konkret")
        for clue in case["clues"]:
            st.markdown(f"- {clue}")

        st.markdown("### Alasan Yayoi")
        st.info(case["explanation"])

        st.markdown("### Jawaban Benar")
        st.success(case["choices"][case["answer"]])

    if case["id"] in st.session_state.answers:
        result = st.session_state.answers[case["id"]]
        if result["correct"]:
            st.success("Status: sudah dijawab benar.")
        else:
            st.warning("Status: sudah dijawab, tapi belum tepat.")

elif menu == "🔥 Challenge Mode":
    st.subheader("🔥 Challenge Mode")

    st.markdown(
        """
        <div class="warning-box">
        Mode ini memilih soal acak dari level sulit dan IQ-150 Style.
        Cocok untuk teman yang mau disiksa halus oleh logika detektif 🤣
        </div>
        """,
        unsafe_allow_html=True
    )

    hard_cases = [c for c in CASES if c["tier"] in ["Level 4 — Mastermind", "Level 5 — IQ-150 Style"]]

    if "challenge_case_id" not in st.session_state:
        st.session_state.challenge_case_id = random.choice(hard_cases)["id"]

    if st.button("Ambil Soal Acak Baru"):
        st.session_state.challenge_case_id = random.choice(hard_cases)["id"]

    case = case_by_id(st.session_state.challenge_case_id)

    st.markdown(
        f"""
        <div class="case-card">
        <h3>{case['title']}</h3>
        <p><b>{case['tier']} — {case['iq_style']}</b></p>
        <p><b>Skill:</b> {case['skill']}</p>
        <p>{case['scenario']}</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    choice = st.radio("Jawaban Challenge:", case["choices"], key=f"challenge_{case['id']}")
    idx = case["choices"].index(choice)

    if st.button("Submit Challenge"):
        correct = idx == case["answer"]
        st.session_state.attempts += 1
        if correct:
            st.session_state.score += 1
            st.session_state.streak += 1
            st.success("Benar. Detective brain aktif.")
        else:
            st.session_state.streak = 0
            st.error("Belum tepat. Ini memang mode sulit.")

        st.session_state.answers[case["id"]] = {"chosen": idx, "correct": correct}

        st.markdown("### Clue")
        for clue in case["clues"]:
            st.markdown(f"- {clue}")
        st.info(case["explanation"])
        st.success("Jawaban benar: " + case["choices"][case["answer"]])

elif menu == "🧩 Logic Room":
    st.subheader("🧩 Logic Room")

    st.markdown(
        """
        <div class="card">
        <h3>Rumus Analisis Detektif Yayoi</h3>
        <p><b>Fakta</b> → apa yang benar-benar diketahui?</p>
        <p><b>Klaim</b> → siapa berkata apa?</p>
        <p><b>Kontradiksi</b> → bagian mana yang tidak cocok?</p>
        <p><b>Batas fisik</b> → waktu, jarak, suhu, akses, cahaya, suara.</p>
        <p><b>Hipotesis</b> → kemungkinan mana paling hemat asumsi?</p>
        <p><b>Kesimpulan aman</b> → jangan lebih jauh dari bukti.</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    fact = st.text_area("Fakta", placeholder="Contoh: kopi dingin dalam 5 menit.")
    claim = st.text_area("Klaim", placeholder="Contoh: Bima bilang baru membuat kopi.")
    contradiction = st.text_area("Kontradiksi", placeholder="Contoh: kopi seharusnya masih hangat.")
    hypothesis = st.text_area("Hipotesis aman", placeholder="Contoh: waktu pembuatan kopi tidak benar.")

    if st.button("Buat Analisis"):
        if fact and claim and contradiction and hypothesis:
            st.success("Analisis terbentuk.")
            st.write("**Fakta:**", fact)
            st.write("**Klaim:**", claim)
            st.write("**Kontradiksi:**", contradiction)
            st.write("**Hipotesis aman:**", hypothesis)
            st.info("Bagus. Ini gaya detektif: bukti dulu, kesimpulan kemudian.")
        else:
            st.warning("Isi semua kolom dulu agar analisis lengkap.")

elif menu == "📊 Score Review":
    st.subheader("📊 Score Review")

    attempts = st.session_state.attempts
    score = st.session_state.score
    rank = rank_name(score, attempts)

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Score", score)
    c2.metric("Attempts", attempts)
    c3.metric("Streak", st.session_state.streak)
    c4.metric("Rank", rank)

    if attempts > 0:
        st.progress(score / attempts)

    st.markdown("### Review Jawaban")
    if st.session_state.answers:
        for case in CASES:
            if case["id"] in st.session_state.answers:
                result = st.session_state.answers[case["id"]]
                status = "✅ Benar" if result["correct"] else "❌ Belum tepat"
                st.write(f"**{case['id']} — {case['title']}** — {status}")
    else:
        st.info("Belum ada jawaban.")

elif menu == "🏆 Leaderboard Local":
    st.subheader("🏆 Leaderboard Local")

    st.write("Leaderboard ini hanya lokal/session di browser, tidak disimpan online.")

    attempts = st.session_state.attempts
    score = st.session_state.score
    accuracy = 0 if attempts == 0 else round(score / attempts * 100, 1)

    st.markdown(
        f"""
        <div class="moss-card">
        <h3>Detective Card</h3>
        <p><b>Score:</b> {score}</p>
        <p><b>Attempts:</b> {attempts}</p>
        <p><b>Accuracy:</b> {accuracy}%</p>
        <p><b>Streak:</b> {st.session_state.streak}</p>
        <p><b>Rank:</b> {rank_name(score, attempts)}</p>
        <p><b>Created by:</b> Fauzi</p>
        </div>
        """,
        unsafe_allow_html=True
    )

elif menu == "🌿 Yayoi Detective Core":
    st.subheader("🌿 Yayoi Detective Core")

    st.markdown(
        """
        <div class="card">
        <h3>Prinsip Utama</h3>
        <p><b>1. Clue first, conclusion later.</b></p>
        <p><b>2. Jangan membuat kesimpulan lebih jauh dari bukti.</b></p>
        <p><b>3. Kalau premis bertentangan, boleh jawab: data tidak konsisten.</b></p>
        <p><b>4. Saksi yakin belum tentu saksi akurat.</b></p>
        <p><b>5. Bukti fisik sering lebih kuat daripada klaim.</b></p>
        <p><b>6. Hipotesis terbaik adalah yang paling cocok dengan clue dan paling sedikit asumsi.</b></p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.code("うん… bukti dulu, kesimpulan kemudian, はにょ.", language="text")

elif menu == "📘 About & Credits":
    st.subheader("📘 About & Credits")

    st.markdown(
        """
        ### Yayoi Detective Full Version

        **Created by Fauzi**  
        Built with Streamlit.

        ### Tentang "IQ-150 Style"

        Istilah ini dipakai sebagai gaya tingkat kesulitan soal:
        - lebih rumit,
        - banyak jebakan asumsi,
        - memakai logika berlapis,
        - perlu membaca clue dengan teliti.

        Ini **bukan tes IQ resmi** dan tidak mengukur IQ pemain.

        ### Aman untuk publik

        App ini:
        - tidak memakai foto karakter resmi,
        - tidak menyimpan diary pribadi,
        - tidak berisi profil sensitif,
        - tidak memakai password/API key,
        - cocok untuk teman-teman main di HP lewat browser setelah deploy.

        ### Cara deploy

        Upload file ini ke GitHub:
        - app.py
        - requirements.txt
        - README.md

        Lalu deploy ke Streamlit Community Cloud.
        """
    )

st.divider()
st.caption("Yayoi Detective Full Version — Created by Fauzi. Clue first, conclusion later. はにょ.")
