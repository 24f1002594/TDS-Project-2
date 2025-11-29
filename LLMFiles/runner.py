
import pandas as pd

csv_file = "demo-audio-data.csv"
cutoff = 29112

df = pd.read_csv(csv_file)

# Filter numbers less than the cutoff
filtered_numbers_less = df[df['96903'] < cutoff]['96903'].tolist()

# Calculate the sum of these numbers
sum_less_than_cutoff = sum(filtered_numbers_less)

print(f"Sum of numbers less than {cutoff}: {sum_less_than_cutoff}")

# Let's also try summing numbers greater than the cutoff
filtered_numbers_greater = df[df['96903'] > cutoff]['96903'].tolist()
sum_greater_than_cutoff = sum(filtered_numbers_greater)
print(f"Sum of numbers greater than {cutoff}: {sum_greater_than_cutoff}")
