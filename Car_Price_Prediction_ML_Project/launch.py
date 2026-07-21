"""
PakWheels Price Estimator - Launcher
Double-click Launch App.bat or run: python launch.py
"""
import os
import sys
import time
import socket
import subprocess
import webbrowser

PORT = 8501
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))

def is_port_open(port):
    try:
        s = socket.create_connection(('127.0.0.1', port), timeout=1)
        s.close()
        return True
    except Exception:
        return False

def main():
    print()
    print("  ==========================================")
    print("       PakWheels Price Estimator")
    print("  ==========================================")
    print()

    # If already running, just open the browser
    if is_port_open(PORT):
        print("  Server already running. Opening browser...")
        time.sleep(1)
        webbrowser.open(f"http://localhost:{PORT}")
        return

    print("  Starting server...")
    print("  Loading model - please wait 30-60 seconds...")
    print()

    app_py = os.path.join(SCRIPT_DIR, "app.py")

    proc = subprocess.Popen(
        [sys.executable, "-m", "streamlit", "run", app_py,
         "--server.headless=true",
         f"--server.port={PORT}"],
        cwd=SCRIPT_DIR
    )

    # Poll until server is ready
    print("  Waiting", end="", flush=True)
    for i in range(120):
        if proc.poll() is not None:
            print("\n\n  ERROR: Server crashed. See output above.")
            input("  Press Enter to exit...")
            return
        if is_port_open(PORT):
            break
        print(".", end="", flush=True)
        time.sleep(1)
    else:
        print("\n\n  ERROR: Server timed out after 120 seconds.")
        proc.terminate()
        input("  Press Enter to exit...")
        return

    print(" Done!")
    print()
    print("  Opening browser at http://localhost:{PORT}".format(PORT=PORT))
    time.sleep(2)
    webbrowser.open(f"http://localhost:{PORT}")

    print()
    print("  ------------------------------------------")
    print("  App is running! Close this window to stop.")
    print("  ------------------------------------------")
    print()

    try:
        proc.wait()
    except KeyboardInterrupt:
        print("\n  Shutting down...")
        proc.terminate()

if __name__ == "__main__":
    main()
