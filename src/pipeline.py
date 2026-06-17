import sys
import os

sys.path.append(os.getcwd())
from src.collector import collect_all

if __name__ == "__main__":
    collect_all()