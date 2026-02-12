FILE_DATA = "Data_Game.txt"
#PROGRAM KOLEKSI GAME
# ===== WARNA ANSI =====
RESET = "\033[0m"
BOLD = "\033[1m"
CYAN = "\033[96m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
RED = "\033[91m"

# ---------- FUNGSI ----------
def tampil_menu():
    print(CYAN + BOLD)
    print("╔════════════════════════════════════╗")
    print("║        🎮 KOLEKSI GAME 🎮          ║")
    print("╠════════════════════════════════════╣")
    print("║ 1. ➕ Tambah Nama Game             ║")
    print("║ 2. 📋 Tampilkan Nama Game          ║")
    print("║ 3. 🔍 Cari Game (Judul/Tahun)     ║")
    print("║ 4. ❌ Keluar                       ║")
    print("╚════════════════════════════════════╝")
    print(RESET)

def tambah_game():
    print(YELLOW + "\n📝 TAMBAH GAME BARU" + RESET)
    judul = input("🎮 Nama Game   : ")
    developer = input("👨‍💻 Developer   : ")
    device = input("💻 Device       : ")
    genre = input("🎯 Genre        : ")

    while True:
        tahun = input("📅 Tahun Rilis  : ")
        if tahun.isdigit() and len(tahun) == 4:
            break
        else:
            print(RED + "⚠ Tahun harus angka 4 digit!" + RESET)

    with open(FILE_DATA, "a") as file:
        file.write(f"{judul}|{developer}|{device}|{genre}|{tahun}\n")

    print(GREEN + "\n✅ Game berhasil ditambahkan!\n" + RESET)

def lihat_game():
    try:
        with open(FILE_DATA, "r") as file:
            data = file.readlines()

        if not data:
            print(RED + "📭 Belum ada data game" + RESET)
        else:
            print(CYAN + BOLD + "\n📚 DAFTAR GAME\n" + RESET)
            for i, baris in enumerate(data, start=1):
                game = baris.strip().split("|")
                print(f"{BOLD}{i}. 🎮 Judul     :{RESET} {game[0]}")
                print(f"   👨‍💻 Developer : {game[1]}")
                print(f"   💻 Device     : {game[2]}")
                print(f"   🎯 Genre      : {game[3]}")
                print(f"   📅 Tahun      : {game[4]}")
                print("─" * 36)

    except FileNotFoundError:
        print(RED + "⚠ File data belum tersedia" + RESET)

def cari_game():
    kata_kunci = input("🔍 Masukkan Judul atau Tahun: ").lower()
    ditemukan = False

    try:
        with open(FILE_DATA, "r") as file:
            for baris in file:
                game = baris.strip().split("|")

                # game[0] = judul, game[4] = tahun
                if kata_kunci in game[0].lower() or kata_kunci == game[4]:
                    print(GREEN + "\n🎯 GAME DITEMUKAN" + RESET)
                    print(f"🎮 Judul     : {game[0]}")
                    print(f"👨‍💻 Developer : {game[1]}")
                    print(f"💻 Device     : {game[2]}")
                    print(f"🎯 Genre      : {game[3]}")
                    print(f"📅 Tahun      : {game[4]}")
                    print("─" * 30)
                    ditemukan = True

        if not ditemukan:
            print(RED + "❌ Data tidak ditemukan" + RESET)

    except FileNotFoundError:
        print(RED + "📭 Data game masih kosong" + RESET)

# ---------- PROGRAM UTAMA ----------
while True:
    tampil_menu()
    pilihan = input("👉 Pilih menu (1-4): ")

    if pilihan == "1":
        tambah_game()
    elif pilihan == "2":
        lihat_game()
    elif pilihan == "3":
        cari_game()
    elif pilihan == "4":
        print(GREEN + "\n🙏 TERIMA KASIH, PROGRAM SELESAI.\n" + RESET)
        break
    else:
        print(RED + "⚠ Pilihan tidak valid!" + RESET)
