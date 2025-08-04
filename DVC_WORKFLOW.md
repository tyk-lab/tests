# DVC操作流程实验指南

## 项目概述
这个项目演示了DVC的核心功能：
- 数据版本控制
- 机器学习管道管理
- 实验跟踪
- 远程存储

## DVC操作流程详解

### 1. 数据版本控制

```bash
# 追踪大文件（数据、模型等）
dvc add data/raw_data.csv

# 查看DVC状态
dvc status

# 查看数据信息
dvc data status
```

### 2. 管道管理

```bash
# 运行整个管道
dvc repro

# 运行特定阶段
dvc repro prepare
dvc repro train

# 查看管道状态
dvc dag

# 查看管道依赖图
dvc dag --full
```

### 3. 实验跟踪

```bash
# 查看实验指标
dvc metrics show

# 比较不同实验
dvc metrics diff

# 查看参数
dvc params show
```

### 4. 远程存储操作

```bash
# 推送数据到远程存储
dvc push

# 从远程存储拉取数据
dvc pull

# 检查远程存储状态
dvc status --remote

# 获取特定文件
dvc get <remote-url> <path>
```

### 5. 实验工作流程示例

#### 运行不同的实验：

```bash
# 实验1：默认参数
python src/experiment.py
dvc add models/experiment_model.pkl results/experiment.json
git add . && git commit -m "实验1：默认参数"
dvc push

# 实验2：更多树
python src/experiment.py 200
dvc add models/experiment_model.pkl results/experiment.json
git add . && git commit -m "实验2：200棵树"
dvc push

# 实验3：限制深度
python src/experiment.py 100 10
dvc add models/experiment_model.pkl results/experiment.json
git add . && git commit -m "实验3：限制深度为10"
dvc push
```

#### 比较实验结果：

```bash
# 查看当前指标
dvc metrics show

# 与HEAD~1比较
dvc metrics diff HEAD~1

# 与特定提交比较
dvc metrics diff <commit-hash>
```

#### 回退到之前的实验：

```bash
# 切换到之前的版本
git checkout HEAD~1

# 恢复对应的数据和模型
dvc checkout

# 回到最新版本
git checkout master
dvc checkout
```

### 6. 常用DVC命令总结

| 命令 | 功能 |
|------|------|
| `dvc init` | 初始化DVC仓库 |
| `dvc add` | 追踪文件 |
| `dvc push` | 推送到远程存储 |
| `dvc pull` | 从远程存储拉取 |
| `dvc repro` | 运行管道 |
| `dvc metrics show` | 显示指标 |
| `dvc dag` | 显示依赖图 |
| `dvc status` | 检查状态 |
| `dvc checkout` | 恢复文件版本 |

### 7. 项目文件说明

- `dvc.yaml` - 管道定义文件
- `dvc.lock` - 管道锁定文件（记录精确的依赖和输出）
- `.dvc/config` - DVC配置文件
- `*.dvc` - 数据文件的元数据
- `.gitignore` - Git忽略文件
- `.dvcignore` - DVC忽略文件

### 8. 最佳实践

1. **将小文件（代码、配置）放在Git中，大文件（数据、模型）放在DVC中**
2. **使用有意义的提交信息描述实验变化**
3. **定期推送到远程存储以备份重要数据**
4. **使用分支进行大型实验**
5. **保持管道的可重现性**

### 9. 故障排除

```bash
# 清理缓存
dvc cache dir
dvc gc -w

# 修复权限问题
dvc repair

# 检查配置
dvc config --list

# 验证远程连接
dvc remote list
```

这个实验项目为您提供了完整的DVC学习环境！
