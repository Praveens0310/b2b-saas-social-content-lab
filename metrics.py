import csv, sys
from collections import defaultdict

def engagement_rate(likes, comments, shares, impressions):
    if impressions <= 0:
        return 0.0
    return round((likes + comments + shares) / impressions * 100, 2)

def weekly_report(path):
    by_platform = defaultdict(list)
    with open(path, newline="") as f:
        for row in csv.DictReader(f):
            rate = engagement_rate(int(row["likes"]), int(row["comments"]),
                                   int(row["shares"]), int(row["impressions"]))
            by_platform[row["platform"]].append(rate)
    return {p: round(sum(v) / len(v), 2) for p, v in by_platform.items()}

if __name__ == "__main__":
    for platform, avg in weekly_report(sys.argv[1]).items():
        print(f"{platform}: avg engagement rate {avg}%")
