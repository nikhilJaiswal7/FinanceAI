import os
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor

def run_command(command, cwd=None, shell=True):
    print(f"Executing: {command} in {cwd or '.'}")
    process = subprocess.Popen(
        command,
        cwd=cwd,
        shell=shell,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True
    )
    for line in process.stdout:
        print(line, end="")
    process.wait()
    return process.returncode

def setup_backend():
    print("--- Setting up Backend ---")
    backend_dir = os.path.join(os.getcwd(), "backend")

    # Create venv if it doesn't exist
    if not os.path.exists(os.path.join(backend_dir, "venv")):
        run_command(f'"{sys.executable}" -m venv venv', cwd=backend_dir)

    # Install requirements
    pip_path = os.path.join(backend_dir, "venv", "Scripts", "pip") if os.name == "nt" else os.path.join(backend_dir, "venv", "bin", "pip")
    run_command(f'"{pip_path}" install -r requirements.txt', cwd=backend_dir)

    # Seed database
    python_path = os.path.join(backend_dir, "venv", "Scripts", "python") if os.name == "nt" else os.path.join(backend_dir, "venv", "bin", "python")
    run_command(f'"{python_path}" seed.py', cwd=backend_dir)
    print("Backend setup complete.")

def setup_frontend():
    print("--- Setting up Frontend ---")
    frontend_dir = os.path.join(os.getcwd(), "frontend")
    run_command("npm install", cwd=frontend_dir)
    print("Frontend setup complete.")

def start_backend():
    print("--- Starting Backend ---")
    backend_dir = os.path.join(os.getcwd(), "backend")
    python_path = os.path.join(backend_dir, "venv", "Scripts", "python") if os.name == "nt" else os.path.join(backend_dir, "venv", "bin", "python")
    # Run uvicorn
    run_command(f'"{python_path}" -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload --reload-exclude "logs/*" --reload-exclude "*.db"', cwd=backend_dir)

def start_frontend():
    print("--- Starting Frontend ---")
    frontend_dir = os.path.join(os.getcwd(), "frontend")
    run_command("npm run dev", cwd=frontend_dir)

def main():
    # 1. Setup
    setup_backend()
    setup_frontend()
    
    # 2. Start both in parallel
    print("--- Starting Application ---")
    print("Backend will be at http://localhost:8000")
    print("Frontend will be at http://localhost:4000")
    
    with ThreadPoolExecutor(max_workers=2) as executor:
        executor.submit(start_backend)
        # Give backend a moment to start
        time.sleep(2)
        executor.submit(start_frontend)

if __name__ == "__main__":
    main()
