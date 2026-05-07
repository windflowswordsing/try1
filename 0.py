import csv

# 读取文件
with open('data.txt', 'r', encoding='utf-8') as f:
    lines = [line.strip() for line in f.readlines() if line.strip()]

# 从 S 开头的行开始收集数据
start_idx = None
for i, line in enumerate(lines):
    if line.startswith('S') and line[1:].isdigit():
        start_idx = i
        break

data_lines = lines[start_idx:]
students = []

# 每 10 行一个学生（你一共10个字段）
for i in range(0, len(data_lines), 10):
    row = data_lines[i:i+10]
    if len(row) == 10:
        students.append(row)

# 写入 CSV
with open('students_complete.csv', 'w', newline='', encoding='utf-8-sig') as f:
    writer = csv.writer(f)
    writer.writerow([
        'student_id', 'cgpa', 'branch', 'college_tier',
        'python_skill', 'dsa_skill', 'ml_skill', 'web_dev_skill',
        'coding_score', 'communication_score'
    ])
    writer.writerows(students)

print(f"✅ 成功写入 {len(students)} 条记录！")