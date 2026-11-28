# 最终Adapter选择说明

## 最终选择
- Adapter路径：~/LLaMA-Factory/saves/qwen2_5_7b_chatmed/lora/
- 对应配置：qwen2_5_7b_chatmed.yaml
- 基础模型：~/models/Qwen2.5-7B-Instruct

## 选择理由
1. 平均分最高：7.6分，是所有版本中最高的
2. 达到验收要求：比基线提升10.1%，超过10%的验收标准
3. 提升样本比例：70%的测试样本评分提升，超过60%的要求
4. 退化样本比例：仅10%的样本退化，远低于20%的上限
5. 回答质量：回答分点详细，符合真实医患对话风格，内容准确性高

## 与其他版本对比
| 版本 | 平均分 | 对比基线 | 是否达标 |
|------|--------|----------|----------|
| 基线（原始模型） | 6.9分 | - | - |
| 第一版（旧数据集） | 5.2分 | -24.6% | ❌ |
| 第二版（降学习率） | 6.35分 | -8% | ❌ |
| 第三版（换数据集2epoch） | 7.4分 | +7.2% | ❌（未达10%） |
| **最终版（换数据集3epoch）** | **7.6分** | **+10.1%** | **✅** |

## 已解决的问题
- 跑题问题：通过降学习率和换数据集解决
- 回答过短问题：通过换用详细医患对话数据集解决
- 显存不足问题：通过降低cutoff_len和batch_size、使用4bit量化解决
- 训练OOM问题：通过调整batch_size和cutoff_len解决

## 未解决的问题
- 胃疼反酸问题回答变短（轻微退化，可接受）
- vLLM部署因flashinfer编译兼容性问题未成功，改用Flask+transformers部署
- Python版本为3.11而非验收要求的3.10（LLaMA-Factory要求>=3.11）

## 第三天合并使用的路径
- 基础模型：~/models/Qwen2.5-7B-Instruct
- LoRA Adapter：~/LLaMA-Factory/saves/qwen2_5_7b_chatmed/lora/
- 合并输出：~/LLaMA-Factory/saves/qwen2_5_7b_chatmed/merged/
