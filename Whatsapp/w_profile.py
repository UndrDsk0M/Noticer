import os
import shutil
import subprocess
from pathlib import Path


def run_whatsapp_js():
    repo_root = Path(__file__).resolve().parent
    whatsapp_dir = repo_root 
import os
import shutil
import subprocess
import signal
import sys
from pathlib import Path


def _print_help():
    print("node not found and no NVM detected. Install Node or NVM and try again.")
    print("Examples:")
    
    print("  curl -fsSL https://raw.githubusercontent.com/nvm-sh/nvm/v0.39.4/install.sh | bash")
    print("  export NVM_DIR=\"$HOME/.var/app/com.visualstudio.code/config/nvm\"")
    print("  . \"$NVM_DIR/nvm.sh\" && nvm install --lts && nvm use --lts")
    print("  cd Whatsapp && node whatsapp.js")


def run_whatsapp_js():
    repo_root = Path(__file__).resolve().parent
    whatsapp_dir = repo_root 

    if not whatsapp_dir.exists():
        print(f"Error: {whatsapp_dir} does not exist")
        return 2

    # 1) If node is on PATH, run it directly (streams output)
    node_bin = shutil.which("node")
    if node_bin:
        print(f"Using node at: {node_bin}")
        proc = subprocess.Popen([node_bin, "w_profile.js"], cwd=str(whatsapp_dir))
        try:
            proc.wait()
            return proc.returncode
        except KeyboardInterrupt:
            print("Interrupted — terminating node process...")
            proc.terminate()
            try:
                proc.wait(timeout=5)
            except Exception:
                proc.kill()
            return 130

    # 2) Try sourcing common NVM installations and run via bash -lc so it loads nvm
    nvm_locations = [
        os.path.expanduser("$HOME/.var/app/com.visualstudio.code/config/nvm"),
        os.path.expanduser("$HOME/.nvm"),
        os.path.expanduser("$HOME/.local/share/nvm"),
    ]

    for loc in nvm_locations:
        nvm_sh = Path(loc) / "nvm.sh"
        if nvm_sh.exists():
            print(f"Found nvm at {loc}; sourcing and running node via nvm...")
            bash_cmd = f'. "{nvm_sh}" && nvm install --lts >/dev/null 2>&1 || true && nvm use --lts >/dev/null 2>&1 || true && node w_profile.js'
            proc = subprocess.Popen(bash_cmd, cwd=str(whatsapp_dir), shell=True, executable="/bin/bash")
            try:
                proc.wait()
                return proc.returncode
            except KeyboardInterrupt:
                print("Interrupted — terminating bash/node process...")
                proc.terminate()
                try:
                    proc.wait(timeout=5)
                except Exception:
                    proc.kill()
                return 130

    # 3) If NVM_DIR is set but nvm.sh not found above, try using it directly
    nvm_env = os.environ.get("NVM_DIR")
    if nvm_env:
        nvm_sh = Path(nvm_env) / "nvm.sh"
        if nvm_sh.exists():
            print(f"Sourcing NVM_DIR at {nvm_env} and running node...")
            bash_cmd = f'. "{nvm_sh}" && nvm install --lts >/dev/null 2>&1 || true && nvm use --lts >/dev/null 2>&1 || true && node w_profile.js'
            proc = subprocess.Popen(bash_cmd, cwd=str(whatsapp_dir), shell=True, executable="/bin/bash")
            try:
                proc.wait()
                return proc.returncode
            except KeyboardInterrupt:
                print("Interrupted — terminating bash/node process...")
                proc.terminate()
                try:
                    proc.wait(timeout=5)
                except Exception:
                    proc.kill()
                return 130

    # 4) Nothing found — instruct the user
    _print_help()
    return 1


if __name__ == "__main__":
    code = run_whatsapp_js()
    sys.exit(code)
