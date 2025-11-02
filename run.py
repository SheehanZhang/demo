import subprocess
import sys

backend = subprocess.Popen(
    [sys.executable, "-m", "uvicorn", "server:app", "--reload"],
    cwd="fastapi"
)

frontend = subprocess.Popen(
    ["npm", "run", "serve"],
    cwd="ui",
    shell=True         
)

try:
    backend.wait()
    frontend.wait()
except KeyboardInterrupt:
    print("Closing")
    backend.terminate()
    frontend.terminate()
