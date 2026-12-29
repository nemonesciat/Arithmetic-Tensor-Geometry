"""Estimators for the fixed-form study. Requires NumPy and user-supplied feature arrays.
Rows are 30 calibration cases followed by 30 evaluation cases.
No evaluation outcomes are used in the fits.
"""
import numpy as np

def ridge(X, Y, idx, standardize=False):
    X=np.asarray(X,dtype=float)
    train=X[idx]
    x0=train.mean(0)
    y=Y[idx]
    y0=y.mean(0)
    scale=np.maximum(train.std(0),1e-12) if standardize else 1
    z=(train-x0)/scale
    gram=z@z.T
    penalty=.25*np.trace(gram)/len(idx)
    if penalty==0:
        return np.broadcast_to(y0,(len(X),*np.shape(y0)))
    return y0+(((X-x0)/scale)@z.T)@np.linalg.solve(gram+penalty*np.eye(len(idx)),y-y0)

def predict(X, native, half, unit, middle, standardize=False):
    """X is the feature matrix. Supply 30 training booleans per scale.
    Columns of middle are correctness at scales 1.25, 1.5 and 1.75.
    Only the grid version of the action rule was evaluated.
    """
    native,half,unit,middle=[np.asarray(z,dtype=bool) for z in (native,half,unit,middle)]
    assert len(X)==60 and native.shape==half.shape==unit.shape==(30,) and middle.shape==(30,3)
    idx=np.flatnonzero(native)
    if not len(idx):
        raise ValueError('No successful calibration cases')
    risk=ridge(X,(~unit).astype(float),idx,standardize)[30:]
    scores=ridge(X,(~middle).astype(float),idx,standardize)[30:]
    utility=np.stack([np.where(k==native,0,np.where(k,1,-3)) for k in [half,unit]],axis=1)
    value=ridge(X,utility,np.arange(30),standardize)[30:]
    actions=np.where(value.max(1)>.15,np.where(value[:,0]>=value[:,1],.5,1.),0.)
    return risk,scores,actions
