from utils import load_data, save_data

# ✅ This function MUST exist
def problem_management():
    try:
        tickets = load_data("data/tickets.json")
        problems = load_data("data/problems.json")

        issue_count = {}

        # Count issues
        for t in tickets:
            issue = t.get("issue", "Unknown")
            issue_count[issue] = issue_count.get(issue, 0) + 1

        # Create problem if repeated >= 5 times
        for issue, count in issue_count.items():
            if count >= 5:
                problems.append({
                    "issue": issue,
                    "count": count
                })

        save_data("data/problems.json", problems)

        print("✅ Problem management check completed")

    except Exception as e:
        print("Error in problem management:", e)