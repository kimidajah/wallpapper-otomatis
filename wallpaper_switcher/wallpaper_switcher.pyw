import os
import json
import requests
import ctypes
import random
import time

# Lokasi folder gambar
wallpaper_dir = os.path.expanduser("C:\\Users\\hilma\\Documents\\pictures")

# Pastikan folder ada
os.makedirs(wallpaper_dir, exist_ok=True)

# === Membaca Access Key dan Keyword dari File JSON ===
with open("secret.json", "r") as f:
    access_data = json.load(f)
    access_key = access_data.get("access_key")

with open("config.json", "r") as f:
    config_data = json.load(f)
    keyword = config_data.get("keyword", "anime")

# === Fungsi mengambil gambar dari Unsplash ===
def download_wallpapers(keyword, count=10):
    url = f"https://api.unsplash.com/search/photos?query={keyword}&per_page={count}&client_id={access_key}"
    response = requests.get(url)
    data = response.json()

    if "results" not in data:
        print("❌ Gagal mengambil gambar dari Unsplash:", data)
        return []

    image_urls = [img["urls"]["full"] for img in data["results"]]
    return image_urls

# === Fungsi mengganti wallpaper Windows ===
def set_wallpaper(image_path):
    ctypes.windll.user32.SystemParametersInfoW(20, 0, image_path, 3)

# === Fungsi membatasi jumlah file di folder (maks 20) ===
def limit_wallpapers(folder, max_files=20):
    files = [os.path.join(folder, f) for f in os.listdir(folder) if f.endswith(".jpg") or f.endswith(".png")]

    # Jika jumlah file melebihi batas, hapus yang paling lama
    if len(files) > max_files:
        files.sort(key=os.path.getmtime)  # Urutkan berdasarkan waktu modifikasi
        files_to_delete = files[:-max_files]  # Simpan hanya yang lebih lama
        for file_path in files_to_delete:
            try:
                os.remove(file_path)
                print(f"🗑️ Menghapus file lama: {os.path.basename(file_path)}")
            except Exception as e:
                print("⚠️ Gagal menghapus:", e)

# === Fungsi utama ===
def main():
    print(f"🔍 Mengambil gambar dengan keyword: {keyword}")
    image_urls = download_wallpapers(keyword)

    if not image_urls:
        print("❌ Tidak ada gambar ditemukan.")
        return

    print(f"✅ Ditemukan {len(image_urls)} gambar, akan berganti tiap 1 menit...")

    while True:
        # Batasi jumlah file sebelum menambahkan yang baru
        limit_wallpapers(wallpaper_dir, max_files=20)

        image_url = random.choice(image_urls)
        image_name = f"wallpaper_{random.randint(1, 9999)}.jpg"
        image_path = os.path.join(wallpaper_dir, image_name)

        try:
            img_data = requests.get(image_url).content
            with open(image_path, "wb") as handler:
                handler.write(img_data)

            set_wallpaper(image_path)
            print(f"🖼️ Wallpaper diganti: {image_path}")

        except Exception as e:
            print("⚠️ Error:", e)

        time.sleep(60)  # Ganti setiap 1 menit


if __name__ == "__main__":
    main()
