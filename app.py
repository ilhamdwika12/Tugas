"""
Aplikasi Top Up Diamond Game (CLI)
-----------------------------------
Alur:
1. Pilih Game
2. Masukkan User ID & Zone ID (simulasi cek nickname)
3. Pilih Paket Diamond
4. Pilih Metode Pembayaran
5. Konfirmasi Pesanan
6. Cetak Struk / Bukti Transaksi

Jalankan dengan: python aplikasi_topup_diamond.py
Hanya menggunakan library standar Python (tidak perlu install apa pun).
"""

import random
import time
from datetime import datetime

# ======================================================
# DATA (silakan sesuaikan/tambah sesuai kebutuhan)
# ======================================================

GAMES = [
    {"id": "mlbb", "name": "Mobile Legends", "publisher": "Moonton", "icon": "⚔️"},
    {"id": "ff", "name": "Free Fire", "publisher": "Garena", "icon": "🔥"},
    {"id": "pubgm", "name": "PUBG Mobile", "publisher": "Krafton", "icon": "🎯"},
    {"id": "genshin", "name": "Genshin Impact", "publisher": "HoYoverse", "icon": "✨"},
]

PACKAGES = [
    {"id": "p1", "name": "86 Diamonds", "diamond": 86, "bonus": 0, "price": 20000},
    {"id": "p2", "name": "172 Diamonds", "diamond": 172, "bonus": 0, "price": 40000},
    {"id": "p3", "name": "257 Diamonds", "diamond": 257, "bonus": 15, "price": 59000},
    {"id": "p4", "name": "500 Diamonds", "diamond": 500, "bonus": 65, "price": 79000},
    {"id": "p5", "name": "1000 Diamonds", "diamond": 1000, "bonus": 150, "price": 149000},
]

PAYMENT_METHODS = [
    {"id": "qris", "name": "QRIS", "desc": "Bayar dengan scan QR (semua e-wallet & bank)"},
    {"id": "dana", "name": "DANA", "desc": "Bayar via saldo DANA"},
    {"id": "ovo", "name": "OVO", "desc": "Bayar via saldo OVO"},
    {"id": "bank", "name": "Transfer Bank", "desc": "Virtual Account BCA / BRI / Mandiri"},
]

SERVICE_FEE = 1000
SAMPLE_NICKNAMES = ["RezaXStorm", "ShadowBlade99", "LunarKnight", "VelvetFury", "KaisarAngin"]

LINE = "=" * 46


# ======================================================
# UTIL
# ======================================================

def rupiah(n: int) -> str:
    return "Rp " + f"{n:,.0f}".replace(",", ".")


def clear_pause():
    input("\nTekan ENTER untuk lanjut...")


def print_header(title: str):
    print("\n" + LINE)
    print(f" {title}")
    print(LINE)


def ask_choice(prompt: str, options, label_func):
    """Menampilkan daftar pilihan bernomor, mengembalikan item yang dipilih."""
    while True:
        print(f"\n{prompt}")
        for i, opt in enumerate(options, start=1):
            print(f"  {i}. {label_func(opt)}")
        pilihan = input("Pilih nomor: ").strip()
        if pilihan.isdigit() and 1 <= int(pilihan) <= len(options):
            return options[int(pilihan) - 1]
        print("Input tidak valid, coba lagi.")


# ======================================================
# LANGKAH-LANGKAH APLIKASI
# ======================================================

def pilih_game():
    print_header("STEP 1 - PILIH GAME")
    game = ask_choice(
        "Pilih game yang ingin di-top up:",
        GAMES,
        lambda g: f"{g['icon']} {g['name']} ({g['publisher']})",
    )
    print(f"\n✔ Game dipilih: {game['name']}")
    return game


def input_akun():
    print_header("STEP 2 - MASUKKAN ID AKUN")
    while True:
        user_id = input("User ID       : ").strip()
        zone_id = input("Zone ID       : ").strip()
        if user_id and zone_id:
            break
        print("User ID dan Zone ID wajib diisi!\n")

    print("\nMengecek nickname akun...")
    time.sleep(0.8)  # simulasi delay pengecekan ke server game
    nickname = random.choice(SAMPLE_NICKNAMES)
    print(f"✔ Akun ditemukan atas nama: {nickname}")

    konfirmasi = input("\nApakah nickname sudah benar? (y/n): ").strip().lower()
    if konfirmasi != "y":
        print("Silakan periksa kembali User ID / Zone ID kamu.")
        return input_akun()

    return {"user_id": user_id, "zone_id": zone_id, "nickname": nickname}


def pilih_paket():
    print_header("STEP 3 - PILIH NOMINAL DIAMOND")

    def label(p):
        bonus_txt = f" (+{p['bonus']} bonus)" if p["bonus"] else ""
        return f"{p['name']}{bonus_txt} - {rupiah(p['price'])}"

    paket = ask_choice("Pilih paket diamond:", PACKAGES, label)
    print(f"\n✔ Paket dipilih: {paket['name']}")
    return paket


def pilih_pembayaran():
    print_header("STEP 4 - METODE PEMBAYARAN")
    metode = ask_choice(
        "Pilih metode pembayaran:",
        PAYMENT_METHODS,
        lambda m: f"{m['name']} - {m['desc']}",
    )
    print(f"\n✔ Metode dipilih: {metode['name']}")
    return metode


def konfirmasi_pesanan(game, akun, paket, metode):
    print_header("STEP 5 - KONFIRMASI PESANAN")
    total = paket["price"] + SERVICE_FEE

    print(f"Game            : {game['name']}")
    print(f"Akun            : {akun['nickname']} ({akun['user_id']} / {akun['zone_id']})")
    print(f"Paket           : {paket['name']}" + (f" +{paket['bonus']} bonus" if paket["bonus"] else ""))
    print(f"Metode Bayar    : {metode['name']}")
    print("-" * 46)
    print(f"Harga Paket     : {rupiah(paket['price'])}")
    print(f"Biaya Layanan   : {rupiah(SERVICE_FEE)}")
    print(f"Total Bayar     : {rupiah(total)}")

    jawab = input("\nLanjutkan pembayaran? (y/n): ").strip().lower()
    return jawab == "y"


def proses_pembayaran(game, akun, paket, metode):
    print_header("MEMPROSES PEMBAYARAN")
    print("Mohon tunggu, transaksi sedang diproses...")
    time.sleep(1.2)

    order_id = "INV-DM-" + datetime.now().strftime("%y%m%d%H%M%S")
    ref_pay = metode["id"].upper() + datetime.now().strftime("%H%M%S") + str(random.randint(100, 999))
    waktu = datetime.now().strftime("%d %B %Y, %H:%M WIB")
    total_diamond = paket["diamond"] + paket["bonus"]
    total_bayar = paket["price"] + SERVICE_FEE

    return {
        "order_id": order_id,
        "waktu": waktu,
        "ref_pay": ref_pay,
        "total_diamond": total_diamond,
        "total_bayar": total_bayar,
        "game": game,
        "akun": akun,
        "paket": paket,
        "metode": metode,
    }


def cetak_struk(trx):
    print("\n" + LINE)
    print("        BUKTI TRANSAKSI TOP UP DIAMOND")
    print(LINE)
    print(f"  Status          : SUKSES ✔")
    print(f"  ID Pesanan      : {trx['order_id']}")
    print(f"  Waktu           : {trx['waktu']}")
    print("-" * 46)
    print(f"  Game            : {trx['game']['name']}")
    print(f"  User ID         : {trx['akun']['user_id']}")
    print(f"  Zone ID         : {trx['akun']['zone_id']}")
    print(f"  Nickname        : {trx['akun']['nickname']}")
    print("-" * 46)
    print(f"  Paket           : {trx['paket']['name']}")
    if trx["paket"]["bonus"]:
        print(f"  Bonus           : +{trx['paket']['bonus']} diamond")
    print(f"  Total Diamond   : {trx['total_diamond']} diamond")
    print("-" * 46)
    print(f"  Metode Bayar    : {trx['metode']['name']}")
    print(f"  No. Referensi   : {trx['ref_pay']}")
    print(f"  Total Bayar     : {rupiah(trx['total_bayar'])}")
    print(LINE)
    print("     Diamond otomatis masuk ke akun game kamu.")
    print("     Terima kasih telah bertransaksi!")
    print(LINE + "\n")


def simpan_struk_ke_file(trx):
    """Menyimpan struk ke file .txt agar bisa dibuka/dicetak kembali."""
    filename = f"struk_{trx['order_id']}.txt"
    with open(filename, "w", encoding="utf-8") as f:
        f.write("BUKTI TRANSAKSI TOP UP DIAMOND\n")
        f.write(LINE + "\n")
        f.write(f"Status          : SUKSES\n")
        f.write(f"ID Pesanan      : {trx['order_id']}\n")
        f.write(f"Waktu           : {trx['waktu']}\n")
        f.write(f"Game            : {trx['game']['name']}\n")
        f.write(f"User ID         : {trx['akun']['user_id']}\n")
        f.write(f"Zone ID         : {trx['akun']['zone_id']}\n")
        f.write(f"Nickname        : {trx['akun']['nickname']}\n")
        f.write(f"Paket           : {trx['paket']['name']}\n")
        if trx["paket"]["bonus"]:
            f.write(f"Bonus           : +{trx['paket']['bonus']} diamond\n")
        f.write(f"Total Diamond   : {trx['total_diamond']} diamond\n")
        f.write(f"Metode Bayar    : {trx['metode']['name']}\n")
        f.write(f"No. Referensi   : {trx['ref_pay']}\n")
        f.write(f"Total Bayar     : {rupiah(trx['total_bayar'])}\n")
    print(f"📄 Struk juga disimpan ke file: {filename}")


# ======================================================
# MAIN LOOP
# ======================================================

def main():
    print(LINE)
    print("   💎  DIAMOND STORE - TOP UP DIAMOND GAME  💎")
    print(LINE)

    while True:
        game = pilih_game()
        akun = input_akun()
        paket = pilih_paket()
        metode = pilih_pembayaran()

        if konfirmasi_pesanan(game, akun, paket, metode):
            trx = proses_pembayaran(game, akun, paket, metode)
            cetak_struk(trx)
            simpan_struk_ke_file(trx)
        else:
            print("\n❌ Pesanan dibatalkan.")

        lagi = input("Mau top up lagi? (y/n): ").strip().lower()
        if lagi != "y":
            print("\nTerima kasih telah menggunakan Diamond Store. Sampai jumpa!")
            break


if __name__ == "__main__":
    main()
