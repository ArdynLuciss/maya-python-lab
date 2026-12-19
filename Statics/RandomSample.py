

polygon_counts = [1200, 800, 1500, 900, 1100]

n = len(polygon_counts)

total = 0 

for i in range (n):
    total += polygon_counts[i]
    print(total)
sample_mean = total / n 

print("Sample mean is", sample_mean ,"faces")