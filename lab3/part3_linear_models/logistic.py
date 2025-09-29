import numpy as np

def logistic(X, y):
    '''
    LR Logistic Regression.

    INPUT:  X: training sample features, P-by-N matrix.
            y: training sample labels, 1-by-N row vector.

    OUTPUT: w: learned parameters, (P+1)-by-1 column vector.
    '''
    P, N = X.shape
    w = np.zeros((P + 1, 1))
    # YOUR CODE HERE
    # TODO
    # begin answer




    # 添加偏置项：第一行是全1
    X_aug = np.vstack((np.ones((1, N)), X))  # (P+1) x N

    # 初始化参数
    lr = 0.1  # 学习率
    max_iter = 1000  # 最大迭代次数

    for _ in range(max_iter):
        # 预测概率值
        z = np.matmul(w.T, X_aug)  # (1 x N)
        y_hat = 1 / (1 + np.exp(-z))  # sigmoid

        # 计算梯度
        grad = np.matmul(X_aug, (y_hat - y).T) / N  # (P+1 x 1)

        # 更新权重
        w -= lr * grad
    # end answer
    
    return w
