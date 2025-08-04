# DVC实验项目

这是一个用于学习DVC操作流程的简单实验项目。

## 项目结构
- `data/` - 存放原始数据
- `src/` - 源代码
- `models/` - 训练好的模型
- `results/` - 实验结果

## DVC工作流程
1. 数据版本控制
2. 模型训练管道
3. 实验跟踪
4. 远程存储管理

## 使用方法
```bash
# 运行数据处理
dvc repro prepare

# 运行模型训练
dvc repro train

# 查看实验结果
dvc metrics show
```
