"""Synthetic transaction monitoring. This is not an AML or fraud production system."""
from collections import defaultdict, deque
from dataclasses import dataclass, asdict
import math


@dataclass(frozen=True)
class Transaction:
    transaction_id: str
    source: str
    destination: str
    amount: float
    timestamp: int


class Monitor:
    def __init__(self):
        self.events = {}
        self.history = defaultdict(deque)
        self.edges = defaultdict(int)
        self.cases = []
        self.last_timestamp = 0

    def process(self, transaction):
        if transaction.transaction_id in self.events:
            previous = self.events[transaction.transaction_id]
            if previous['transaction'] != asdict(transaction):
                raise ValueError('transaction ID already used for different data')
            return {**previous, 'duplicate': True}
        if not transaction.transaction_id or not transaction.source or not transaction.destination:
            raise ValueError('transaction ID and accounts are required')
        if len(transaction.transaction_id) > 80 or len(transaction.source) > 80 or len(transaction.destination) > 80:
            raise ValueError('identifiers must be at most 80 characters')
        if transaction.source == transaction.destination:
            raise ValueError('source and destination must differ')
        if isinstance(transaction.amount, bool) or not isinstance(transaction.amount, (int, float)) or not math.isfinite(transaction.amount) or not 0 < transaction.amount <= 10000000:
            raise ValueError('amount must be a finite number between 0 and 10000000')
        if isinstance(transaction.timestamp, bool) or not isinstance(transaction.timestamp, int) or transaction.timestamp < self.last_timestamp:
            raise ValueError('timestamps must be nonnegative and in ascending order')
        window = self.history[transaction.source]
        while window and window[0] < transaction.timestamp - 60:
            window.popleft()
        window.append(transaction.timestamp)
        self.edges[(transaction.source, transaction.destination)] += 1
        reasons = []
        if transaction.amount >= 50000:
            reasons.append('Large simulated transfer (at least 50,000)')
        if len(window) >= 3:
            reasons.append('At least three transfers from this account within 60 seconds')
        result = {'transaction': asdict(transaction), 'flagged': bool(reasons), 'reasons': reasons, 'velocity_60s': len(window), 'duplicate': False}
        self.events[transaction.transaction_id] = result
        self.last_timestamp = transaction.timestamp
        if reasons:
            self.cases.append({'case_id': f'CASE-{len(self.cases)+1:04d}', 'transaction_id': transaction.transaction_id, 'status': 'open', 'evidence': list(reasons)})
        return result

    def graph(self):
        return [{'source': a, 'destination': b, 'transfers': count} for (a, b), count in sorted(self.edges.items())]


def demo_events():
    return [Transaction('TX-001', 'A100', 'B200', 1200, 10), Transaction('TX-002', 'A100', 'C300', 800, 25), Transaction('TX-003', 'A100', 'D400', 1500, 40), Transaction('TX-004', 'E500', 'B200', 72000, 50)]
