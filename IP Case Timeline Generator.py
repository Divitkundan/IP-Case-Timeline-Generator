# Made By Divit Kundan
from datetime import datetime, timedelta

date = input("Filing date (YYYY-MM-DD): ")
filing = datetime.strptime(date, "%Y-%m-%d")

print("\n--- IP Timeline ---\n")

print("Publication:", filing + timedelta(days=18*30))  # 18 months
print("Examination Report:", filing + timedelta(days=48*30))  # 48 months
print("Opposition Period:", filing + timedelta(days=18*30 + 120))  # 4 months
