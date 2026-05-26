import os
import subprocess
import sys
from pathlib import Path

if os.name != "nt":
    raise SystemExit("Este script funciona apenas no Windows.")

script_path = Path(__file__).resolve().parent / "lembrete.py"

def _get_desktop_folders() -> list[Path]:
    folders = []
    try:
        result = subprocess.run(
            ["powershell", "-NoProfile", "-Command", "(New-Object -ComObject WScript.Shell).SpecialFolders('Desktop')"],
            capture_output=True,
            text=True,
            check=True,
        )
        desktop_path = result.stdout.strip()
        if desktop_path:
            folders.append(Path(desktop_path))
    except Exception:
        pass

    # Common fallback locations
    folders.append(Path.home() / "Desktop")
    user_profile = os.getenv("USERPROFILE")
    if user_profile:
        folders.append(Path(user_profile) / "Desktop")

    try:
        import ctypes
        from ctypes import wintypes

        CSIDL_DESKTOPDIRECTORY = 0x0010
        SHGFP_TYPE_CURRENT = 0
        buf = ctypes.create_unicode_buffer(wintypes.MAX_PATH)
        ctypes.windll.shell32.SHGetFolderPathW(None, CSIDL_DESKTOPDIRECTORY, None, SHGFP_TYPE_CURRENT, buf)
        if buf.value:
            folders.append(Path(buf.value))
    except Exception:
        pass

    unique_folders = []
    for folder in folders:
        if folder not in unique_folders:
            unique_folders.append(folder)
    return unique_folders

shortcut_paths = []
for desktop_folder in _get_desktop_folders():
    desktop_folder.mkdir(parents=True, exist_ok=True)
    shortcut_paths.append(desktop_folder / "LembreteDeEstudos.lnk")

python_exe = Path(sys.executable).resolve()
pythonw_exe = python_exe.with_name("pythonw.exe")
if pythonw_exe.exists():
    target_exe = pythonw_exe
else:
    target_exe = python_exe

def _ps_quote(value: str) -> str:
    return value.replace("'", "''")

for shortcut_path in shortcut_paths:
    ps_command = (
        "$WshShell = New-Object -ComObject WScript.Shell; "
        f"$Shortcut = $WshShell.CreateShortcut('{_ps_quote(str(shortcut_path))}'); "
        f"$Shortcut.TargetPath = '{_ps_quote(str(target_exe))}'; "
        f"$Shortcut.Arguments = '{_ps_quote(str(script_path))}'; "
        f"$Shortcut.WorkingDirectory = '{_ps_quote(str(script_path.parent))}'; "
        f"$Shortcut.IconLocation = '{_ps_quote(str(target_exe))},0'; "
        "$Shortcut.Save();"
    )
    subprocess.run(["powershell", "-NoProfile", "-Command", ps_command], check=True)
    print(f"Atalho criado em: {shortcut_path}")

print("Clique duas vezes nele para abrir o lembrete a qualquer momento.")
