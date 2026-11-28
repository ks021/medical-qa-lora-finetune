# 医疗问答大模型 LoRA 微调实战项目

基于 Qwen2.5-7B-Instruct，使用 LLaMA-Factory + LoRA 在医疗问答方向进行 SFT 微调，并通过 Flask 服务对外提供问答接口。

## 项目结果

| 版本 | 平均分 | 对比基线 |
| --- | --- | --- |
| 基线（Qwen2.5-7B-Instruct） | 6.9 分 | - |
| 第一版（旧数据集，lr=1e-4，epoch=3） | 5.2 分 | -24.6% |
| 第二版（降学习率，lr=5e-5，epoch=2） | 6.35 分 | -8% |
| 第三版（更换 ChatMed 数据集，epoch=2） | 7.4 分 | +7.2% |
| **最终版（ChatMed，epoch=3）** | **7.6 分** | **+10.1%** |

固定 10 条测试题：7 条提升、2 条持平、1 条轻微退化。训练指标：train_loss 0.980，eval_loss 1.028（epoch 3）。

## 数据与格式

- 数据集：ticoAg/ChatMed_Consult_Dataset（约 54.9 万条真实医患对话）
- 抽样：训练 10000 / 验证 1000 / 测试 1000，Alpaca 格式（instruction / input / output）
- 数据转换脚本见两个子目录下的 `convert.py`、`convert_chatmed.py`
- 原始数据集与切片不随仓库提供，需自行从公开数据集下载后按脚本重建

## 训练配置（LoRA SFT）

- 微调框架：LLaMA-Factory，方法 LoRA + 4bit 量化
- LoRA rank 8 / alpha 16 / dropout 0.05，target 全部线性层
- cutoff_len 512，batch size 2，梯度累积 4
- 学习率 5e-5，cosine 调度，warmup 0.1，3 epoch，fp16
- 完整参数见 `训练配置.yaml`；Adapter 合并导出见 `合并配置.yaml`

## 部署

- `flask_server.py`：加载合并后的模型，提供 POST `/20003/chat` 接口，请求字段 `request_id` / `phone_number` / `query`，返回 `response`。
- vLLM 方案因 flashinfer 与服务器 CUDA/nvcc 版本兼容问题未跑通，最终改用 Flask + transformers 直接加载模型；备选启动命令见 `vLLM 启动命令.txt`。

## 目录说明

```
flask_server.py            模型问答 Flask 服务
训练配置.yaml               SFT 训练参数
合并配置.yaml               Adapter 合并导出参数
评估对比表.md               各版本评分与逐条对比
参数调整记录.md             三轮调参的问题、改动与结果
最终 Adapter 选择说明.md     最终版本选型依据
训练日志说明.md             四轮训练历程与最终参数
接口测试记录.md             接口可用性与异常字段测试
eval_results.json           验证集指标
all_results.json            训练与验证汇总指标
test_questions.json         固定测试问题集
微调回答记录.txt            基线 / 微调后逐条回答对照
基线测试报告.txt            基线模型逐条评价
training_loss.png           训练 loss 曲线
training_eval_loss.png      验证 loss 曲线
医疗问答2chatmed/           ChatMed 数据转换脚本与回答记录
医疗问答medQA/              medQA 数据转换脚本、测试题与基线报告
```

## 边界说明

- 培训实战项目：在共享 GPU 环境完成训练，未上线、无真实用户、未做并发压测。
- 基础模型权重、LoRA Adapter、合并后模型均不随仓库提供。
- 医疗回答仅作技术演示，不构成诊疗建议。
