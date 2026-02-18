import schedule
import subprocess
import time
import sys

def job():
    print("ETLプロセスを開始します...")

    r = subprocess.run(
        [sys.executable, "load_movie_data_to_rds.py"],
        capture_output=True,
        text=True
    )
    print("=== load_movie_data_to_rds.py stdout ===")
    print(r.stdout)
    print("=== load_movie_data_to_rds.py stderr ===")
    print(r.stderr)

    r.check_returncode()

schedule.every(60).minutes.do(job)
job()

while True:
    schedule.run_pending()
    time.sleep(1)
    