# benchmark.py - Simple latency benchmark for SpaCy parsing
import time
import asyncio
from model.nlp_engine import NLPPipeline

async def run_benchmark():
    pipe = NLPPipeline()
    await pipe.initialize()
    
    print("Starting latency benchmark for 50 parsing runs...")
    start = time.perf_counter()
    for i in range(50):
        doc = await pipe.parse_intent_async("Send 2.5 BTC to Alice")
        pipe.extract_transaction_details(doc)
        if i % 10 == 0:
            print(f"Processed {i}/50 runs...")
            
    end = time.perf_counter()
    avg_latency = (end - start) / 50 * 1000
    print(f"Benchmark complete. Average latency: {avg_latency:.2f} ms")

class BenchmarkingReporter:
    """
    Utility class to output detailed latency reporting log statistics
    for inference speed testing.
    """
    def __init__(self, runs=50):
        self.runs = runs
        self.latencies = []
        
    def add_latency(self, val):
        self.latencies.append(val)
        
    def summary(self):
        if not self.latencies:
            return
        print(f"Total Runs: {self.runs}")
        print(f"Min Latency: {min(self.latencies):.2f} ms")
        print(f"Max Latency: {max(self.latencies):.2f} ms")
