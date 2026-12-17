from metrics import engagement_rate, weekly_report
assert engagement_rate(10, 5, 5, 1000) == 2.0
assert engagement_rate(0, 0, 0, 0) == 0.0
report = weekly_report("sample-metrics.csv")
assert set(report) == {"LinkedIn", "X"} and all(v > 0 for v in report.values())
print("3/3 tests pass")
