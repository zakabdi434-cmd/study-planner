# Student Study Planner by Zakariya Abdi

def get_priority_score(priority_text):
    # Converts text priority into numerical score
    priority_text = priority_text.lower()
    if priority_text == "high": return 3
    elif priority_text == "medium": return 2
    else: return 1 # Defaults to low for typos or "low"

def main():
    print("HI. Welcome to the Study Planner by Zakariya Abdi.....")
    
    try:
        total_time = int(input("Enter total available study time (in hours): "))
    except ValueError:
        print("Invalid number. Exiting.")
        return

    assignments = []
    print("\nEnter assignments. Type 'done' when finished.")
    
    while True:
        name = input("\nAssignment name: ")
        if name.lower() == 'done': break
        try:
            time_needed = int(input(f"Hours for '{name}': "))
            priority_text = input(f"Priority for '{name}' (High/Medium/Low): ")
        except ValueError:
            print("Invalid input.")
            continue

        assignments.append({
            "name": name, "time": time_needed,
            "priority": get_priority_score(priority_text), "priority_text": priority_text
        })

    if not assignments:
        print("No assignments entered.")
        return

    # Dynamic Programming part
    n = len(assignments)
    # Create DP table: rows = items, cols = time capacity
    dp = [[0 for _ in range(total_time + 1)] for _ in range(n + 1)]

    for i in range(1, n + 1):
        item = assignments[i - 1]
        for w in range(1, total_time + 1):
            if item["time"] <= w:
                # Max of (Include item, Exclude item)
                dp[i][w] = max(item["priority"] + dp[i - 1][w - item["time"]], dp[i - 1][w])
            else:
                dp[i][w] = dp[i - 1][w]

    # Backtracking to find selected assignments 
    selected = []
    w = total_time
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]: # Item was included
            selected.append(assignments[i - 1])
            w -= assignments[i - 1]["time"]
    selected.reverse()

    # Displayin Results 
    print("\nOPTIMAL PLAN ")
    if not selected:
        print("Not enough time for any assignments.")
    else:
        time_used, score = 0, 0
        for a in selected:
            print(f"- {a['name']} ({a['time']} hrs, {a['priority_text']})")
            time_used += a["time"]
            score += a["priority"]
        print(f"\nTotal Time: {time_used}/{total_time} hrs | Total Score: {score}")
        
        skipped = [a["name"] for a in assignments if a not in selected]
        if skipped: print(f"Skipped: {', '.join(skipped)}")

if __name__ == "__main__":
    main()


    # sample Results 