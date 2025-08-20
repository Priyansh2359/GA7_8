import matplotlib.pyplot as plt
import pandas as pd

data = {
    "Quarter": ["Q1", "Q2", "Q3", "Q4"],
    "RetentionRate": [68.5, 72.0, 71.2, 70.9]
}

df = pd.DataFrame(data)

average = df["RetentionRate"].mean()
print(f"Average Retention Rate: {average:.2f}")

plt.figure(figsize=(5,5))
plt.plot(df["Quarter"], df["RetentionRate"], marker="o", label="Retention Rate")
plt.axhline(average, color="red", linestyle="--", label=f"Avg = {average:.2f}")
plt.axhline(85, color="green", linestyle=":", label="Target = 85")
plt.title("Quarterly Retention Rate")
plt.xlabel("Quarter")
plt.ylabel("Retention (%)")
plt.legend()
plt.savefig("retention.png")
