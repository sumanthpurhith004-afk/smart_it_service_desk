from utils import load_data, save_data
from logger import log_info

FILE = "data/tickets.json"

class Ticket:
    def __init__(self, emp, dept, issue, category):
        self.id = self.generate_id()
        self.emp = emp
        self.dept = dept
        self.issue = issue
        self.category = category
        self.priority = self.set_priority()
        self.status = "Open"

    def generate_id(self):
        data = load_data(FILE)
        return len(data) + 1

    def set_priority(self):
        rules = {
            "Server Down": "P1",
            "Internet Down": "P2",
            "Laptop Slow": "P3",
            "Password Reset": "P4"
        }
        return rules.get(self.issue, "P3")


# ✅ THIS FUNCTION MUST EXIST
def create_ticket(emp, dept, issue, category):
    data = load_data(FILE)
    t = Ticket(emp, dept, issue, category)

    data.append(t.__dict__)
    save_data(FILE, data)

    log_info(f"Ticket Created: {t.id}")
    print("Ticket Created:", t.id)


def view_tickets():
    data = load_data(FILE)
    for t in data:
        print(t)


def close_ticket(ticket_id):
    data = load_data(FILE)

    for t in data:
        if t["id"] == ticket_id:
            t["status"] = "Closed"
            log_info(f"Ticket Closed: {ticket_id}")

    save_data(FILE, data)