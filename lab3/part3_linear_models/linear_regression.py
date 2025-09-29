import numpy as np

def linear_regression(X, y):
    '''
    LINEAR_REGRESSION Linear Regression.

    INPUT:  X: training sample features, P-by-N matrix.
            y: training sample labels, 1-by-N row vector.

    OUTPUT: w: learned perceptron parameters, (P+1)-by-1 column vector.
    '''
    P, N = X.shape
    w = np.zeros((P + 1, 1))
    # YOUR CODE HERE
    # begin answer


    #TODO
    # begin answer
    # 添加偏置项：在第一行加一行全1
    X_aug = np.vstack((np.ones((1, N)), X))  # (P+1) x N

    # 计算解析解：w = (X X^T)^(-1) X y^T
    w = np.linalg.pinv(X_aug @ X_aug.T) @ X_aug @ y.T  # (P+1) x 1
    # end answer
    return w
