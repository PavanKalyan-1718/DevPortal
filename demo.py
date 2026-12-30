"""Exercise scaffold, real HTTP health check, and clean process shutdown."""
import json
import socket
import subprocess
import sys
import tempfile
import time
from urllib.request import urlopen
from portal import scaffold

with tempfile.TemporaryDirectory() as root:
    target=scaffold('demo-service',root)
    subprocess.run([sys.executable,'-m','unittest','discover','-v'],cwd=target,check=True)
    # Bind a dynamically allocated port rather than assuming 8080 is available.
    with socket.socket() as sock:
        sock.bind(('127.0.0.1',0));port=sock.getsockname()[1]
    command='from app import Handler; from http.server import HTTPServer; HTTPServer(("127.0.0.1",'+str(port)+'),Handler).serve_forever()'
    process=subprocess.Popen([sys.executable,'-c',command],cwd=target,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    try:
        for attempt in range(40):
            try:
                with urlopen(f'http://127.0.0.1:{port}/health',timeout=1) as response:
                    assert response.status==200 and response.read()==b'ok'
                break
            except OSError:
                time.sleep(.05)
        else:raise RuntimeError('Generated service failed health check')
        print(json.dumps({'template':'python','generated_tests':'passed','http_health':'passed','container_or_kubernetes_deployment':False},indent=2))
    finally:
        process.terminate();process.wait(timeout=5)
