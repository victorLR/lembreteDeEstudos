import os
import subprocess
import sys
from pathlib import Path

if os.name != "nt":
    raise SystemExit("Este instalador de inicialização funciona apenas no Windows.")

script_path = Path(__file__).resolve().parent / "lembrete.py"
startup_folder = Path(os.getenv("APPDATA")) / "Microsoft" / "Windows" / "Start Menu" / "Programs" / "Startup"
startup_folder.mkdir(parents=True, exist_ok=True)

shortcut_path = startup_folder / "LembreteDeEstudosStartup.lnk"
python_exe = Path(sys.executable).resolve()
pythonw_exe = python_exe.with_name("pythonw.exe")
if pythonw_exe.exists():
    target_exe = pythonw_exe
else:
    target_exe = python_exe


def _ps_quote(value: str) -> str:
    return value.replace("'", "''")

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
print(f"Atalho de inicialização criado em: {shortcut_path}")
print("Agora o lembrete será executado automaticamente toda vez que o Windows iniciar, sem abrir terminal.")
