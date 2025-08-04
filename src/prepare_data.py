import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
import os
import json

def prepare_data():
    """数据预处理"""
    # 读取原始数据
    df = pd.read_csv('data/raw_data.csv')
    print(f"加载原始数据: {df.shape}")
    
    # 分离特征和目标
    X = df.drop('target', axis=1)
    y = df['target']
    
    # 划分训练集和测试集
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    
    # 标准化特征
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    # 转换回DataFrame
    X_train_scaled = pd.DataFrame(X_train_scaled, columns=X.columns)
    X_test_scaled = pd.DataFrame(X_test_scaled, columns=X.columns)
    y_train = y_train.reset_index(drop=True)
    y_test = y_test.reset_index(drop=True)
    
    # 保存处理后的数据
    X_train_scaled.to_csv('data/X_train.csv', index=False)
    X_test_scaled.to_csv('data/X_test.csv', index=False)
    y_train.to_csv('data/y_train.csv', index=False)
    y_test.to_csv('data/y_test.csv', index=False)
    
    # 保存数据统计信息
    stats = {
        'train_samples': len(X_train),
        'test_samples': len(X_test),
        'features': list(X.columns),
        'target_mean': float(y.mean()),
        'target_std': float(y.std())
    }
    
    with open('data/data_stats.json', 'w') as f:
        json.dump(stats, f, indent=2)
    
    print(f"训练集: {X_train_scaled.shape}")
    print(f"测试集: {X_test_scaled.shape}")
    print("数据预处理完成!")

if __name__ == "__main__":
    prepare_data()
