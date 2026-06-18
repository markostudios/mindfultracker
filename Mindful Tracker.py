# Mindful Kings Volunteer Tracker Layout
# 
# Data Storage Layer
#   └── Nested In-Memory Collections (Dictionaries / Lists)
# 
# Functional Layer
#   ├── add_volunteer()
#   ├── log_hours()
#   ├── calculate_totals()
#   └── view_report()
# 
# Control Layer
#   └── main_menu()



# Data Storage Layer
volunteers = {}





# Functional Layer
def add_volunteer():
    print("\n--- Add New Volunteer ---")
    
    # 1. Volunteer Name (Required)
    name = input("Enter volunteer name: ").strip()
    
    # GUARDRAIL: If Volunteer exists, prevent dup
    if name in volunteers:
        print("Error: A volunteer with that name already exists!")
        return
        
    # 2. ROLE (Optional)
    role = input("Enter role (or press Enter to skip): ").strip()
    if role == "":
        role = "General Volunteer"
        
    # 3. Create their nested profile dictionary
    volunteers[name] = {
        "role": role,
        "hours": 0.0
    }
    print(f"Success! '{name}' has been registered as a {role}.")


def log_hours():
    print("\n--- Log Service Hours ---")
    name = input("Enter volunteer name: ").strip()
    if name not in volunteers:
        print("Error: Volunteer not found.")
        return

    try:
        hours = float(input("Enter hours to log: ").strip())
        if hours <= 0:
            raise ValueError
    except ValueError:
        print("Error: Please enter a valid positive number for hours.")
        return

    volunteers[name]["hours"] += hours
    print(f"Success! Logged {hours:.2f} hours for {name}.")