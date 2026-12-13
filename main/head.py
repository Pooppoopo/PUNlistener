import subprocess
import os
import threading
script_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "log.sh")
_process = None
_running = False

def start_stream(script_path, on_line_recieved):
  global _process, _running
  if _running:
    _running = True

def _worker(): 
  global _process
env = os.environ.copy()
env["PYTHONUNBUFFERED"] = "1" 
try: 
  os.chmod(script_path, 0o755)
except OSError: 
  pass

_process = subprocess.Popen(
["/system/bin/sh", script_path],
stdout=subprocess.PIPE,
stderr=subprocess.PIPE,
text=True,
bufsize=1,
errors="replace",
env=env
)

try:
  for line in iter(_process.stdout.readline, ""):
    if not _running:
      break
      clean_line= line.strip()
      if clean_line:
        on_line_recieved(clean_line)
finally:
 if _process: 
  _process.terminate()

thread = threading.Thread(target=_worker, daemon=True)
thread.start()

def stop_stream():
  global _running, _process
  _running = False
if _process: 
  _process.terminate()
  _process = None
