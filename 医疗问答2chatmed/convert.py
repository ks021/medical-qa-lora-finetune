import json
import random

# 1. 读取原始数据
with open('dataset.json', 'r', encoding='utf-8') as f:
    raw_data = json.load(f)

print(f"原始数据条数：{len(raw_data)}")

# 2. 转成 Alpaca 格式
alpaca_data = []
for item in raw_data:
    question = item['question']
    answer_list = item['answer']
    
    # answer 是数组，取第一个元素
    if isinstance(answer_list, list):
        answer = answer_list[0] if answer_list else ""
    else:
        answer = str(answer_list)
    
    # 跳过太短的
    if len(question) < 5 or len(answer) < 10:
        continue
    
    alpaca_data.append({
        "instruction": question,
        "input": "",
        "output": answer
    })

print(f"清洗后数据条数：{len(alpaca_data)}")

# 3. 打乱顺序
random.shuffle(alpaca_data)

# 4. 划分数据集：8000训练 + 1000验证 + 1000测试
train_data = alpaca_data[:8000]
val_data = alpaca_data[8000:9000]
test_data = alpaca_data[9000:10000]

# 5. 保存
with open('train.json', 'w', encoding='utf-8') as f:
    json.dump(train_data, f, ensure_ascii=False, indent=2)

with open('val.json', 'w', encoding='utf-8') as f:
    json.dump(val_data, f, ensure_ascii=False, indent=2)

with open('test.json', 'w', encoding='utf-8') as f:
    json.dump(test_data, f, ensure_ascii=False, indent=2)

print(f"训练集：{len(train_data)} 条")
print(f"验证集：{len(val_data)} 条")
print(f"测试集：{len(test_data)} 条")
print("转换完成！")
