"""Safe local service scaffolding: python3 portal.py NAME --output ./services."""
import argparse
import re
from pathlib import Path

def scaffold(name, output):
    if not re.fullmatch(r'[a-z][a-z0-9-]{0,39}', name):
        raise ValueError('Use a lowercase service slug, maximum 40 characters')
    target = Path(output) / name
    target.mkdir(parents=True, exist_ok=False)
    files = {
        'app.py': 'from http.server import BaseHTTPRequestHandler, HTTPServer\nclass Handler(BaseHTTPRequestHandler):\n def do_GET(self):\n  self.send_response(200 if self.path == "/health" else 404)\n  self.end_headers()\n  self.wfile.write(b"ok" if self.path == "/health" else b"not found")\nif __name__ == "__main__": HTTPServer(("0.0.0.0",8080),Handler).serve_forever()\n',
        'Dockerfile': 'FROM python:3.12-slim\nWORKDIR /app\nCOPY app.py .\nUSER 65534\nEXPOSE 8080\nCMD ["python", "app.py"]\n',
        'test_app.py': 'import unittest\nfrom app import Handler\nclass Smoke(unittest.TestCase):\n def test_handler(self): self.assertTrue(callable(Handler.do_GET))\n',
        '.github/workflows/test.yml': 'name: Service tests\non: [push, pull_request]\njobs:\n  test:\n    runs-on: ubuntu-latest\n    steps:\n      - uses: actions/checkout@v4\n      - uses: actions/setup-python@v5\n        with:\n          python-version: "3.12"\n      - run: python -m unittest discover -v\n',
        'deployment.yaml': f'apiVersion: apps/v1\nkind: Deployment\nmetadata:\n  name: {name}\nspec:\n  replicas: 2\n  selector:\n    matchLabels: {{app: {name}}}\n  template:\n    metadata:\n      labels: {{app: {name}}}\n    spec:\n      containers:\n        - name: service\n          image: {name}:local\n          ports: [{{containerPort: 8080}}]\n          readinessProbe:\n            httpGet: {{path: /health, port: 8080}}\n          resources:\n            requests: {{cpu: 100m, memory: 64Mi}}\n            limits: {{cpu: 500m, memory: 128Mi}}\n'}
    for filename, content in files.items():
        path = target / filename
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content)
    return target

if __name__ == '__main__':
    parser=argparse.ArgumentParser();parser.add_argument('name');parser.add_argument('--output',default='services');args=parser.parse_args()
    print(scaffold(args.name,args.output))
