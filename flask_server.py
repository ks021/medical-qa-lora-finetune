from flask import Flask, request, jsonify
from transformers import AutoModelForCausalLM, AutoTokenizer
import torch

app = Flask(__name__)

# 加载模型
model_path = "saves/qwen2_5_7b_chatmed/merged"
tokenizer = AutoTokenizer.from_pretrained(model_path)
model = AutoModelForCausalLM.from_pretrained(
    model_path,
    torch_dtype=torch.bfloat16,
    device_map="cuda"
)
model.eval()

@app.route("/20003/chat", methods=["POST"])
def chat():
    data = request.get_json()
    
    # 检查必填字段
    required_fields = ["request_id", "phone_number", "query"]
    for field in required_fields:
        if field not in data:
            return jsonify({"error": f"缺少必填字段: {field}"}), 400
    
    request_id = data["request_id"]
    phone_number = data["phone_number"]
    query = data["query"]
    
    # 构造对话
    messages = [
        {"role": "system", "content": "You are a helpful medical assistant."},
        {"role": "user", "content": query}
    ]
    
    text = tokenizer.apply_chat_template(
        messages,
        tokenize=False,
        add_generation_prompt=True
    )
    
    inputs = tokenizer(text, return_tensors="pt").to("cuda")
    
    with torch.no_grad():
        outputs = model.generate(
            **inputs,
            max_new_tokens=512,
            temperature=0.7,
            top_p=0.8,
            repetition_penalty=1.05
        )
    
    response = tokenizer.decode(outputs[0][inputs["input_ids"].shape[1]:], skip_special_tokens=True)
    
    return jsonify({
        "request_id": request_id,
        "phone_number": phone_number,
        "response": response
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=20003)

