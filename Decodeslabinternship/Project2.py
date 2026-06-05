total_spent = 0

print("====================================")
print("     DECODELABS EXPENSE TRACKER     ")
print("====================================")
print("Commands: Type your amount or 'exit'")
print("------------------------------------")

while True:
    user_input = input("➔ Enter amount: ").strip()

    if user_input.lower() == "exit":
        break

    try:
        expense = int(user_input)

        if expense < 0:
            print("❌ Invalid Data: Amount cannot be negative.\n")
            continue

        total_spent = total_spent + expense
        print(f"💰 Real-Time Total: {total_spent}")
        print("------------------------------------")

    except ValueError:
        print("❌ Invalid Data\n")

print("====================================")
print("         SESSION TERMINATED         ")
print(f"📊 Final Accumulated Total: {total_spent}")
print("====================================")
