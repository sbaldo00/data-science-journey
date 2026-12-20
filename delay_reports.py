import sys
import statistics

if len(sys.argv) < 2:
    sys.exit("Usage: python delay_reports.py <delay1> <delay2> ...")

delays = []

for delay in sys.argv[1:]:
    try:
        delay_f = float(delay)
    except ValueError:
        sys.exit(f"Invalid delay value: {delay}")
    else:
        delays.append(delay_f)

print(f"Number of recorded trips: {len(delays)}")
print(f"Mean delay: {statistics.mean(delays):.2f} min")
print(f"Median delay: {statistics.median(delays):.2f} min")    