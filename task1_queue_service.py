"""
Task 1: Service request processing simulation using queue.Queue.

- Automatically generates requests and enqueues them.
- Sequentially dequeues and "processes" them.
- Follows the provided pseudocode structure.
"""

from queue import Queue, Full, Empty
from dataclasses import dataclass, field
from typing import Optional
import itertools
import random
import time

@dataclass
class Request:
    """Represents a single service request."""
    id: int
    payload: dict = field(default_factory=dict)

queue: Queue[Request] = Queue(maxsize=100)  # bounded to avoid unbounded growth
_id_counter = itertools.count(1)

def generate_request() -> Optional[Request]:
    """
    Create a new request and add it to the queue.
    Returns the created Request or None if queue is full.
    """
    req = Request(
        id=next(_id_counter),
        payload={
            "priority": random.choice(["low", "normal", "high"]),
            "issue": random.choice(["password_reset", "network", "billing", "bug_report"]),
            "created_at": time.time(),
        },
    )
    try:
        queue.put_nowait(req)
        print(f"[ENQUEUE] Request #{req.id} ({req.payload['issue']}, {req.payload['priority']})")
        return req
    except Full:
        print("[WARN] Queue is full. Skipping generation this tick.")
        return None

def process_request() -> None:
    """
    If queue is not empty: dequeue and 'process' the request.
    Else: print that the queue is empty.
    """
    try:
        req = queue.get_nowait()
    except Empty:
        print("[INFO] Queue is empty. Nothing to process.")
        return

    # Simulate processing time (faster for the demo)
    print(f"[DEQUEUE] Processing request #{req.id} ...")
    time.sleep(random.uniform(0.05, 0.2))
    print(f"[DONE] Request #{req.id} processed.")
    queue.task_done()

def main() -> None:
    """
    Main program loop:
    - Continuously generate and process requests.
    - Press Ctrl+C to exit.
    """
    print("Service center simulation started. Press Ctrl+C to exit.")
    try:
        while True:
            # Generate 0–3 requests this tick
            for _ in range(random.randint(0, 3)):
                generate_request()

            # Process up to 2 requests this tick
            for _ in range(2):
                process_request()

            # Small delay to make output readable and simulate time flow
            time.sleep(0.3)
    except KeyboardInterrupt:
        print("\n[EXIT] Stopping simulation...")
        while not queue.empty():
            process_request()
        print("[EXIT] All done.")

if __name__ == "__main__":
    main()