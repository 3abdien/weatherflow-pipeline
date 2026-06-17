import sys
import os

sys.path.append(os.getcwd())
from src.collector import collect_all

if __name__ == "__main__":
    collect_all()

import sys
import os

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, PROJECT_ROOT)

from apscheduler.schedulers.blocking import BlockingScheduler
from src.collector import collect_all
from src.models import init_db

# Initialize database
init_db()

# Create scheduler
scheduler = BlockingScheduler()

# Run collect_all every 10 minutes
scheduler.add_job(
    collect_all,
    'interval',
    minutes=10,
    id='weather_pipeline'
)

if __name__ == "__main__":
    print(" WeatherFlow Pipeline started.")
    print(" Collecting data every 10 minutes.")
    print("Press Ctrl+C to stop.\n")

    # Run once immediately on startup
    collect_all()

    # Then start the scheduler
    scheduler.start()