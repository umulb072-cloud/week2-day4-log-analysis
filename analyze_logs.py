import pandas as pd

# Read the cleaned telecom logs
df = pd.read_csv("cleaned_telecom_logs.csv")

print("===== TELECOM LOG DATA =====")
print(df)
def count_connections(data):
    successful = (data["Status"] == "Success").sum()
    failed = (data["Status"] == "Failed").sum()

    return successful, failed
successful, failed = count_connections(df)

print("\n===== CONNECTION STATISTICS =====")
print("Successful Connections:", successful)
print("Failed Connections:", failed)