data = input().split()

k = int(data[0])
Text = data[1]

kmers = []

for i in range(len(Text) - k + 1):
    kmers.append(Text[i:i+k])

print(" ".join(kmers))
