# Lesional Dice

This repository aims to serve not as a formal definition, but as a proposal for one, while inviting discussion as to what actually Lesional Dice Similarity Coefficient (DSC), also known as lesion-wise DSC, is.

This metric has been used and referenced extensively in many papers when evaluating automatic methods for multiple sclerosis lesion segmentation; however, I have seen few implementations. This may be due to its relative straightforwardnes: everyone is familiar it's voxel-level counterpart, which is well-defined and multiple examples of implementations can be found online. However, how exactly it should be translated when dealing with lesions does not seem straightforward to me at all.

The voxel-wise Dice Similarity Coefficient between two sets $A$ and $B$ is defined as follows:

$$
\mathrm{DSC}_{(A,B)} = 2\frac{|A \cap B|}{|A|+|B|} = \frac{2\times TP}{2\times TP + FP +FN}
$$

where $|\cdot|$ refers to a set's cardinality, $TP$ means true positives, $FP$ false positives, and $FN$ false negatives. To define $FP$ and $FN$, I use the definitions detailed in Karimaghaloo, Arnold, and Arbel (2016); as well as Gaj, Ontaneda, and Nakamura (2021). The logic of the code here found is heavily inspired by the evaluation code for [Ander Elkoroaristizabal's Master thesis](https://github.com/ander-elkoroaristizabal/nnunet-ms-segmentation).

In the case of defining $TP$, I flip Karimaghaloo's definition and, instead of bounding its value by the number of connected components (or lesions) in the predicted mask, I bound it by the number of ground truth lesions[^1]. Hence, the definition is:
> The number of ground truth lesions that have been overlapped with at least one voxel with the predicted mask.

[^1]: The original definition of TP by Karimaghaloo et al. is:  

    *We consider a detected region as a true positive (TP) if it has at least one voxel overlapping with our ground truth.*  
    
    The consequences of my change in this definition is that $TP$ and $FP$ do not sum to the total number of lesions in prediction anymore.

In turn, $FP$ is defined as:
> The number of lesion ids in prediction that DO NOT overlap at least one foreground voxel from the ground truth mask.

Finally, $FN$ is defined as:
> The number of lesions in ground truth that DO NOT overlap with at least one foreground voxel from the prediction.


## References

**Adaptive multi-level conditional random fields for detection and
segmentation of small enhanced pathology in medical images** \
Karimaghaloo Z, Arnold L D, Arbel T \
Medical Image Analysis Jan 2016; 17-30 [[link](https://doi.org/10.1016/j.media.2015.06.004)]

**Automatic segmentation of gadolinium-enhancing lesions in multiple 
sclerosis using deep learning from clinical MRI** \
Gaj S, Ontaneda D, Nakamura K \
PLoS ONE 16(9) 2021; [[link](https://doi.org/10.1371/journal.pone.0255939)]