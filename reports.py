from utils import load_data

# ✅ This function MUST exist
def generate_report():
    try:
        data = load_data("data/tickets.json")

        if not data:
            print("No tickets found")
            return

        total = len(data)
        closed = len([t for t in data if t["status"] == "Closed"])
        open_t = total - closed

        high_priority = len([t for t in data if t["priority"] == "P1"])

        print("\n===== REPORT =====")
        print("Total Tickets:", total)
        print("Open Tickets:", open_t)
        print("Closed Tickets:", closed)
        print("High Priority Tickets:", high_priority)

    except Exception as e:
        print("Error generating report:", e)