import re
from datetime import datetime
from collections import Counter

def analyze_logs(log_file):
    """Analyze log file and generate summary report"""
    
    error_count = 0
    warning_count = 0
    info_count = 0
    errors = []
    
    # Read log file
    with open(log_file, 'r') as f:
        lines = f.readlines()
    
    # Analyze each line
    for line in lines:
        if 'ERROR' in line:
            error_count += 1
            errors.append(line.strip())
        elif 'WARNING' in line:
            warning_count += 1
        elif 'INFO' in line:
            info_count += 1
    
    # Generate report
    print("=" * 50)
    print("LOG ANALYSIS REPORT")
    print(f"Generated: {datetime.now()}")
    print("=" * 50)
    print(f"Total lines analyzed: {len(lines)}")
    print(f"INFO count:    {info_count}")
    print(f"WARNING count: {warning_count}")
    print(f"ERROR count:   {error_count}")
    print("=" * 50)
    
    if errors:
        print("\nERRORS FOUND:")
        for error in errors:
            print(f"  → {error}")
    else:
        print("\nNo errors found!")
    
    # Health status
    print("\nSYSTEM HEALTH STATUS:")
    if error_count == 0:
        print("✅ HEALTHY — No errors detected")
    elif error_count < 5:
        print("⚠️  WARNING — Some errors detected")
    else:
        print("❌ CRITICAL — Multiple errors detected")

# Sample log generator for testing
def generate_sample_logs():
    sample_logs = """2026-06-11 10:00:01 INFO Application started successfully
2026-06-11 10:01:15 INFO User login successful
2026-06-11 10:02:30 WARNING High memory usage detected: 85%
2026-06-11 10:03:45 ERROR Database connection failed
2026-06-11 10:04:00 INFO Retrying database connection
2026-06-11 10:04:05 INFO Database connection restored
2026-06-11 10:05:00 WARNING Response time exceeded threshold: 2.5s
2026-06-11 10:06:00 ERROR API endpoint /users returned 500
2026-06-11 10:07:00 INFO System running normally
2026-06-11 10:08:00 INFO Scheduled backup completed"""
    
    with open('system.log', 'w') as f:
        f.write(sample_logs)
    print("Sample log file created!")

if __name__ == "__main__":
    # Generate sample logs first
    generate_sample_logs()
    
    # Analyze the logs
    analyze_logs('system.log')