"""Stateless replay of predefined synthetic transactions on Vercel."""
import json
from http.server import BaseHTTPRequestHandler
from engine import Monitor, demo_events

class handler(BaseHTTPRequestHandler):
    def do_POST(self):
        monitor = Monitor()
        for event in demo_events():
            monitor.process(event)
        body = json.dumps({'transactions': list(monitor.events.values()), 'cases': monitor.cases, 'graph': monitor.graph()}).encode()
        self.send_response(200)
        self.send_header('Content-Type', 'application/json; charset=utf-8')
        self.send_header('Content-Length', str(len(body)))
        self.send_header('Cache-Control', 'no-store')
        self.send_header('X-Content-Type-Options', 'nosniff')
        self.end_headers()
        self.wfile.write(body)
