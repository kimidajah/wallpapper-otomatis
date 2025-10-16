import os
import shutil

# Path file program kamu (yang .pyw)
script_path = r"C:\Users\hilma\Documents\wallpaper_switcher\wallpaper_switcher.pyw"

# Folder Startup Windows (program di sini akan jalan otomatis saat login)
startup_folder = os.path.join(os.getenv('APPDATA'), r"Microsoft\Windows\Start Menu\Programs\Startup")

# Shortcut yang akan dibuat
shortcut_path = os.path.join(startup_folder, "WallpaperSwitcher.lnk")

# Buat shortcut menggunakan PowerShell
ps_command = f'''
$WshShell = New-Object -ComObject WScript.Shell;
$Shortcut = $WshShell.CreateShortcut("{shortcut_path}");
$Shortcut.TargetPath = "pythonw.exe";
$Shortcut.Arguments = '"{script_path}"';
$Shortcut.Save();
'''

os.system(f'powershell -Command "{ps_command}"')

print(f"✅ Shortcut berhasil dibuat di startup: {shortcut_path}")
print("Sekarang program akan berjalan otomatis saat Windows dinyalakan.")
