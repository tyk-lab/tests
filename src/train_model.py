import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, r2_score
import joblib
import json
import os

def train_model():
    """训练机器学习模型"""
    # 加载训练数据
    X_train = pd.read_csv('data/X_train.csv')
    y_train = pd.read_csv('data/y_train.csv').squeeze()
    X_test = pd.read_csv('data/X_test.csv')
    y_test = pd.read_csv('data/y_test.csv').squeeze()
    
    print(f"训练数据: {X_train.shape}")
    print(f"测试数据: {X_test.shape}")
    
    # 训练线性回归模型
    lr_model = LinearRegression()
    lr_model.fit(X_train, y_train)
    
    # 训练随机森林模型
    rf_model = RandomForestRegressor(n_estimators=100, random_state=42)
    rf_model.fit(X_train, y_train)
    
    # 预测
    lr_pred = lr_model.predict(X_test)
    rf_pred = rf_model.predict(X_test)
    
    # 计算指标
    lr_mse = mean_squared_error(y_test, lr_pred)
    lr_r2 = r2_score(y_test, lr_pred)
    
    rf_mse = mean_squared_error(y_test, rf_pred)
    rf_r2 = r2_score(y_test, rf_pred)
    
    # 保存模型
    os.makedirs('models', exist_ok=True)
    joblib.dump(lr_model, 'models/linear_regression.pkl')
    joblib.dump(rf_model, 'models/random_forest.pkl')
    
    # 保存指标
    metrics = {
        'linear_regression': {
            'mse': float(lr_mse),
            'r2': float(lr_r2)
        },
        'random_forest': {
            'mse': float(rf_mse),
            'r2': float(rf_r2)
        }
    }
    
    os.makedirs('results', exist_ok=True)
    with open('results/metrics.json', 'w') as f:
        json.dump(metrics, f, indent=2)
    
    # 保存预测结果
    predictions = pd.DataFrame({
        'true': y_test,
        'lr_pred': lr_pred,
        'rf_pred': rf_pred
    })
    predictions.to_csv('results/predictions.csv', index=False)
    
    print(f"线性回归 - MSE: {lr_mse:.4f}, R²: {lr_r2:.4f}")
    print(f"随机森林 - MSE: {rf_mse:.4f}, R²: {rf_r2:.4f}")
    print("模型训练完成!")

if __name__ == "__main__":
    train_model()
