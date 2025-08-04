import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, r2_score
import joblib
import json
import os
import sys

def train_experiment(n_estimators=100, max_depth=None):
    """运行实验：使用不同的超参数训练模型"""
    # 加载数据
    X_train = pd.read_csv('data/X_train.csv')
    y_train = pd.read_csv('data/y_train.csv').squeeze()
    X_test = pd.read_csv('data/X_test.csv')
    y_test = pd.read_csv('data/y_test.csv').squeeze()
    
    # 训练模型
    model = RandomForestRegressor(
        n_estimators=n_estimators,
        max_depth=max_depth,
        random_state=42
    )
    model.fit(X_train, y_train)
    
    # 预测和评估
    pred = model.predict(X_test)
    mse = mean_squared_error(y_test, pred)
    r2 = r2_score(y_test, pred)
    
    # 保存模型和结果
    os.makedirs('models', exist_ok=True)
    os.makedirs('results', exist_ok=True)
    
    joblib.dump(model, 'models/experiment_model.pkl')
    
    # 保存实验参数和结果
    experiment_results = {
        'parameters': {
            'n_estimators': n_estimators,
            'max_depth': max_depth
        },
        'metrics': {
            'mse': float(mse),
            'r2': float(r2)
        }
    }
    
    with open('results/experiment.json', 'w') as f:
        json.dump(experiment_results, f, indent=2)
    
    print(f"实验完成 - MSE: {mse:.4f}, R²: {r2:.4f}")
    print(f"参数: n_estimators={n_estimators}, max_depth={max_depth}")

if __name__ == "__main__":
    # 从命令行获取参数，如果没有则使用默认值
    n_estimators = int(sys.argv[1]) if len(sys.argv) > 1 else 100
    max_depth = int(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[2] != 'None' else None
    
    train_experiment(n_estimators, max_depth)
