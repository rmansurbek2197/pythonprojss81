import psutil
import os
import time

class MemoryProfiler:
    def __init__(self):
        self.process = psutil.Process(os.getpid())

    def get_memory_usage(self):
        return self.process.memory_info().rss / (1024 * 1024)

    def profile(self, func):
        def wrapper(*args, **kwargs):
            mem_before = self.get_memory_usage()
            result = func(*args, **kwargs)
            mem_after = self.get_memory_usage()
            print(f"Memory usage before: {mem_before} MB")
            print(f"Memory usage after: {mem_after} MB")
            print(f"Memory usage change: {mem_after - mem_before} MB")
            return result
        return wrapper

profiler = MemoryProfiler()

@profiler.profile
def example_function():
    large_list = [i for i in range(1000000)]
    time.sleep(1)
    del large_list

example_function()