"""Local synthetic monitoring demonstration with no external dependencies."""
import json
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from engine import Monitor, Transaction, demo_events

monitor = Monitor()
lock = threading.Lock()

class Handler(BaseHTTPRequestHandler):
    def reply(self, status, body, kind='application/json; charset=utf-8'):
        content = body if isinstance(body, bytes) else json.dumps(body).encode()
        self.send_response(status)
        self.send_header('Content-Type', kind)
        self.send_header('Content-Length', str(len(content)))
        self.send_header('Cache-Control', 'no-store')
        self.send_header('X-Content-Type-Options', 'nosniff')
        self.end_headers()
        self.wfile.write(content)

    def do_GET(self):
        if self.path == '/':
            self.reply(200, Path(__file__).with_name('index.html').read_bytes(), 'text/html; charset=utf-8')
        elif self.path == '/api/state':
            with lock:
                self.reply(200, {'transactions': list(monitor.events.values()), 'cases': list(monitor.cases), 'graph': monitor.graph()})
        else:
            self.reply(404, {'error': 'Not found'})

    def do_POST(self):
        global monitor
        with lock:
            if self.path == '/api/demo':
                monitor = Monitor()
                for event in demo_events():
                    monitor.process(event)
                return self.reply(200, {'transactions': list(monitor.events.values()), 'cases': list(monitor.cases), 'graph': monitor.graph()})
            if self.path != '/api/transactions':
                return self.reply(404, {'error': 'Not found'})
            try:
                length = int(self.headers.get('Content-Length', '0'))
                if not 0 < length <= 4096:
                    raise ValueError('Invalid request size')
                data = json.loads(self.rfile.read(length))
                if not isinstance(data, dict) or set(data) != {'transaction_id', 'source', 'destination', 'amount', 'timestamp'}:
                    raise ValueError('Unexpected transaction fields')
                if not all(isinstance(data[k], str) for k in ('transaction_id', 'source', 'destination')):
                    raise ValueError('Identifiers must be strings')
                self.reply(200, monitor.process(Transaction(**data)))
            except (ValueError, UnicodeDecodeError, TypeError) as error:
                self.reply(400, {'error': str(error)})

if __name__ == '__main__':
    print('FraudGraph local demo: http://127.0.0.1:8001', flush=True)
    ThreadingHTTPServer(('127.0.0.1', 8001), Handler).serve_forever()
