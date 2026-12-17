
raw_scores = [85, -10, 92, 105, 70, 92, -5, 88]

# Dùng set để kiểm tra trùng O(1) và giữ nguyên dữ liệu gốc raw_scores
seen = set()
clean_scores = []

for x in raw_scores:
    if 0 <= x <= 100 and x not in seen:
        seen.add(x)
        clean_scores.append(x)

top3 = sorted(clean_scores, reverse=True)[:3]

print('Top 3      :', top3)
print('Dữ liệu gốc:', raw_scores)
