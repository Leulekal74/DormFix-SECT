import csv


def pert_te(o: float, m: float, p: float) -> float:
    return (o + 4 * m + p) / 6


pert_items = {
    "F": (9, 12, 15),
    "G": (8, 10, 12),
    "I": (3, 4, 5),
    "K": (5, 6, 7),
}

print("PERT Expected Durations (TE):")
for task_id, (o, m, p) in pert_items.items():
    print(f"  {task_id}: TE = {pert_te(o, m, p):.2f} days")

with open("schedule/dormfix_schedule.csv", newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

critical = [r["ID"] for r in rows if r["Critical"] == "Yes"]
total_cp_days = sum(int(r["Duration_Days"]) for r in rows if r["Critical"] == "Yes")
print("\nCritical Path:", " -> ".join(critical))
print(f"Total Critical Path Duration: {total_cp_days} working days")
