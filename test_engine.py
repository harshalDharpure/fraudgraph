import unittest
import json
import threading
import urllib.request
from http.server import ThreadingHTTPServer
from engine import Monitor, Transaction, demo_events
from app import Handler
from api.demo import handler as VercelHandler

class MonitorTests(unittest.TestCase):
    def test_replay_and_evidence(self):
        monitor = Monitor()
        results = [monitor.process(event) for event in demo_events()]
        self.assertEqual([x['flagged'] for x in results], [False, False, True, True])
        self.assertEqual(len(monitor.cases), 2)
        self.assertEqual(len(monitor.graph()), 4)

    def test_duplicate_is_idempotent_and_conflicts_rejected(self):
        monitor = Monitor()
        event = demo_events()[0]
        monitor.process(event)
        self.assertTrue(monitor.process(event)['duplicate'])
        self.assertEqual(monitor.graph()[0]['transfers'], 1)
        with self.assertRaises(ValueError):
            monitor.process(Transaction(event.transaction_id, event.source, event.destination, 9, event.timestamp))

    def test_velocity_window_and_order(self):
        monitor = Monitor()
        monitor.process(Transaction('1','A','B',1,1))
        monitor.process(Transaction('2','A','C',1,62))
        self.assertEqual(monitor.process(Transaction('3','A','D',1,63))['velocity_60s'], 2)
        with self.assertRaises(ValueError):
            monitor.process(Transaction('4','A','D',1,5))

    def test_http_demo_replay(self):
        server = ThreadingHTTPServer(('127.0.0.1', 0), Handler)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            url = f'http://127.0.0.1:{server.server_port}'
            with urllib.request.urlopen(url) as response:
                self.assertIn(b'FraudWatch AI', response.read())
            with urllib.request.urlopen(urllib.request.Request(url + '/api/demo', data=b'')) as response:
                self.assertEqual(len(json.load(response)['cases']), 2)
        finally:
            server.shutdown()
            server.server_close()
            thread.join()

    def test_serverless_replay_is_isolated(self):
        server = ThreadingHTTPServer(('127.0.0.1', 0), VercelHandler)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            url = f'http://127.0.0.1:{server.server_port}/api/demo'
            for _ in range(2):
                with urllib.request.urlopen(urllib.request.Request(url, data=b'')) as response:
                    result = json.load(response)
                    self.assertEqual(len(result['transactions']), 4)
                    self.assertEqual(len(result['cases']), 2)
        finally:
            server.shutdown()
            server.server_close()
            thread.join()

if __name__ == '__main__':
    unittest.main()
