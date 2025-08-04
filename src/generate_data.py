import pandas as pd
import numpy as np
import os

def generate_sample_data():
    """生成示例数据集"""
    # 设置随机种子以确保可重现性
    np.random.seed(42)
    
    # 生成样本数据
    n_samples = 1000
    
    # 特征数据
    data = {
        'feature1': np.random.normal(0, 1, n_samples),
        'feature2': np.random.normal(0, 1, n_samples),
        'feature3': np.random.uniform(-1, 1, n_samples),
        'feature4': np.random.exponential(1, n_samples)
    }
    
    # 创建目标变量（基于特征的线性组合加噪声）
    data['target'] = (
        2 * data['feature1'] + 
        1.5 * data['feature2'] - 
        0.5 * data['feature3'] + 
        0.3 * data['feature4'] + 
        np.random.normal(0, 0.1, n_samples)
    )
    
    df = pd.DataFrame(data)
    
    # 确保输出目录存在
    os.makedirs('data', exist_ok=True)
    
    # 保存原始数据
    df.to_csv('data/raw_data.csv', index=False)
    print(f"已生成原始数据: {df.shape[0]} 行, {df.shape[1]} 列")
    print(f"数据保存到: data/raw_data.csv")
    
    return df

if __name__ == "__main__":
    generate_sample_data()
