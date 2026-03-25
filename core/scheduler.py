from collections import deque

class CPUScheduler:
    def __init__(self, max_history=20):
        self.history = deque(maxlen=max_history)

    def update(self, processes):
        if not processes:
            return
        
        # pick process with highest CPU usage
        top = max(processes, key=lambda p: p['cpu_percent'])
        self.history.append(top['name'])

    def get_timeline(self):
        return list(self.history)