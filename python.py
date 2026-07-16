import sys
import os
import platform

print("hello world")
print(f"Python version: {sys.version}")
print(f"Platform: {platform.system()}")
print(f"Current directory: {os.getcwd()}")
print(f"User: {os.getenv('USERNAME')}")
print(f"Processor: {platform.processor()}")
print(f"Architecture: {platform.architecture()}")