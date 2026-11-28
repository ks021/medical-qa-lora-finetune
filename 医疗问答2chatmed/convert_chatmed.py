import json
import random

# 读取原始数据
input_file = "ChatMed_Consult-v0.3.json"
data = []

with open(input_file, "r", encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        if not line:
            continue
        item = json.loads(line)
        query = item.get("query", "").strip()
        response = item.get("response", "").strip()
        
        # 过滤太短的
        if len(query) < 5 or len(response) < 20:
            continue
        
        data.append({
            "instruction": query,
            "input": "",
            "output": response
        })

print(f"原始数据量: {len(data)}")

# 随机打乱
random.seed(42)
random.shuffle(data)

# 划分：取10000条训练，1000条验证，1000条测试
train_data = data[:10000]
val_data = data[10000:11000]
test_data = data[11000:12000]

# 保存
def save_json(data, filename):
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

save_json(train_data, "train.json")
save_json(val_data, "val.json")
save_json(test_data, "test.json")

print(f"训练集: {len(train_data)} 条")
print(f"验证集: {len(val_data)} 条")
print(f"测试集: {len(test_data)} 条")
print("转换完成！")
