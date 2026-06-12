from typing import List, Dict, Set
from collections import defaultdict
from functools import reduce

# 1. Store data and calculate total time per user
def total_time_per_user(logs: List[Dict]) -> Dict[str, float]:
    """Calculates cumulative duration for each unique user."""
    user_times = defaultdict(float) # [cite: 138, 139]
    for log in logs:
        user_times[log["user"]] += log["duration"] # [cite: 140]
    return dict(user_times)

# 2. Identify the top k most active users
def most_active_users(logs: List[Dict], k: int) -> List[str]:
    """Returns the roll numbers of the top K users based on duration."""
    totals = total_time_per_user(logs) # [cite: 141]
    # Sorting users by total duration in descending order
    return [
        user for user, _ in sorted(
            totals.items(), 
            key=lambda x: x[1], 
            reverse=True
        )[:k] # [cite: 142]
    ]

# 3. Get all unique actions performed
def unique_actions(logs: List[Dict]) -> Set[str]:
    """Returns a set of all unique apps or websites visited."""
    return {log["action"] for log in logs} # [cite: 143, 144]

# 4. Compute total activity time using reduce
def total_activity_time(logs: List[Dict]) -> float:
    """Uses reduce to aggregate duration across all logs."""
    return reduce(lambda acc, log: acc + log["duration"], logs, 0.0) # [cite: 145, 146]

# --- Example Usage ---
if __name__ == "__main__":
    sample_logs = [
        {"user": "CSB24028", "action": "VS Code", "duration": 45.5},
        {"user": "CSB24001", "action": "Browser", "duration": 20.0},
        {"user": "CSB24028", "action": "GitHub", "duration": 15.0},
    ]
    
    print(f"Total time per user: {total_time_per_user(sample_logs)}")
    print(f"Top 1 user: {most_active_users(sample_logs, 1)}")
    print(f"Unique Actions: {unique_actions(sample_logs)}")
    print(f"Total Batch Activity Time: {total_activity_time(sample_logs)}")