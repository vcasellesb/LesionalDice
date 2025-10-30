import numpy as np
from scipy.ndimage import label
import pandas as pd


def _lesional_dice(gt_labeled: np.ndarray,
                   pred_bin: np.ndarray,
                   ncomp_gt: int,
                   ncomp_pred: int,
                   gt_bin: np.ndarray = None):

    if gt_bin is None:
        gt_bin = gt_labeled.astype(bool, copy=True)

    tp = len(pd.unique((gt_labeled * pred_bin).ravel())[1:])
    fp = ncomp_pred - tp
    fn = ncomp_gt - tp

    num = 2 * tp
    denom = num + fp + fn
    if denom == 0:
        return np.nan
    return num / denom, tp, fp, fn

def lesional_dice(gt: np.ndarray, pred: np.ndarray, struct: np.ndarray = None):
    gt = gt.astype(bool, copy=False)
    pred = pred.astype(bool, copy=False)

    gt_labeled, ncomp_gt = label(gt, structure=struct)
    _, ncomp_pred = label(pred, structure=struct)
    del _

    return _lesional_dice(gt_labeled, pred, ncomp_gt, ncomp_pred, gt)


def _new_lesional_dice(
    gt: np.ndarray,
    pred: np.ndarray,
    gt_labeled: np.ndarray,
    pred_labeled: np.ndarray,
    ncomp_gt: int,
    ncomp_pred: int
):
    all_vals_gt = set(range(1, ncomp_gt+1))
    all_vals_pred = set(range(1, ncomp_pred+1))

    tp_gt = set(pd.unique((gt_labeled * pred).ravel())) - {0}
    tp_pred = set(pd.unique((pred_labeled * gt).ravel())) - {0}

    fp = all_vals_pred - tp_pred
    fn = all_vals_gt - tp_gt
    tp = len(tp_gt)
    fp = len(fp)
    fn = len(fn)
    num = 2 * tp
    denom = num + fp + fn
    dc =  num / denom
    return dc, tp, fp, fn

def new_lesional_dice(
    gt,
    pred
):
    """
    Inspired from:
    https://github.com/ander-elkoroaristizabal/nnunet-ms-segmentation/blob/44e95ca5f6860a25074ef910a9e91c47464fc660/custom_scripts/F_evaluate_quantitative.py#L104

    See: https://chatgpt.com/share/68f24e1d-75e8-8001-a7fb-da2905c21f1f
    Also: https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0255939#sec002
    """
    gt_labeled, ncomp_gt = label(gt)
    pred_labeled, ncomp_pred = label(pred)
    return _new_lesional_dice(gt, pred, gt_labeled, pred_labeled, ncomp_gt, ncomp_pred)
