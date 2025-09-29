import numpy as np

def svm(X, y):
    '''
    SVM Support vector machine.

    INPUT:  X: training sample features, P-by-N matrix.
            y: training sample labels, 1-by-N row vector.

    OUTPUT: w: learned perceptron parameters, (P+1)-by-1 column vector.
            num: number of support vectors

    '''
    P, N = X.shape
    w = np.zeros((P + 1, 1))
    num = 0

    # YOUR CODE HERE
    # Please implement SVM with scipy.optimize. You should be able to implement
    # it within 20 lines of code. The optimization should converge wtih any method
    # that support constrain.
    #TODO
    # begin answer
    from scipy.optimize import minimize

    # 添加偏置项
    X_aug = np.vstack((np.ones((1, N)), X))  # (P+1) x N
    y = y.reshape(-1)  # 转成 (N,) 向量

    # 构造 Gram 矩阵
    K = (X_aug.T @ X_aug) * np.outer(y, y)  # (N x N)

    # 目标函数（对偶形式，最小化负的对偶目标）
    def loss(alpha):
        return 0.5 * alpha @ K @ alpha - np.sum(alpha)

    # 约束条件：sum(alpha_i * y_i) = 0
    cons = {'type': 'eq', 'fun': lambda alpha: np.dot(alpha, y)}

    # 边界条件：alpha_i >= 0
    bounds = [(0, None)] * N

    # 初始化 alpha
    alpha0 = np.zeros(N)

    # 求解
    res = minimize(loss, alpha0, bounds=bounds, constraints=cons)

    alpha = res.x

    # 计算权重向量 w
    w = X_aug @ (alpha * y).reshape(-1, 1)  # (P+1 x 1)

    # 支持向量数量
    num = np.sum(alpha > 1e-5)

    # end answer
    return w, num

