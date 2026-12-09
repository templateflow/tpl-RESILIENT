"""Write a T1w template of tpl-RESILIENT from the authors' file on OSF (https://osf.io/u4gtw/).

The authors' T1w templates (revision 1 of 2021-02-17) are float32 images with values from
about -0.5 to 0.3, the range of an MP2RAGE uniform image. The copies TemplateFlow took in
September 2021 held round(1e4 * x / P99.9(x)) cast to int16: in every cohort more than a
million voxels fell below -32768 and wrapped around to bright values, and the brain-masked
images came out all zeros (their 99.9th percentile is 0).

This script reads the authors' values x, adds 0.5 so that they run from 0 to about 0.8, and,
when given the authors' brain mask, sets the voxels outside it to 0 (the authors' brain-masked
image is their T1w times their mask). The result y is stored as round(y / slope) in int16,
with scl_slope = max(y[y > 0]) / 32767 and scl_inter 0: the file reads as x + 0.5 within half
a step. A value that does not fit in int16 stops the script instead of wrapping. Grid and
affine follow the authors' file; the sform and qform carry code 5 (template).

Usage: python rescale_t1w.py OSF_T1W OUT_FILE [OSF_MASK]
e.g.   python rescale_t1w.py tpl-RESILIENT_cohort-1_T1w.nii.gz \
           cohort-1/tpl-RESILIENT_cohort-1_T1w.nii.gz
       python rescale_t1w.py tpl-RESILIENT_cohort-1_T1w.nii.gz \
           cohort-1/tpl-RESILIENT_cohort-1_desc-brain_T1w.nii.gz \
           tpl-RESILIENT_cohort-1_desc-brain_mask.nii.gz
"""

import sys

import nibabel as nb
import numpy as np

src, out = sys.argv[1:3]
im = nb.load(src)
y = im.get_fdata(dtype=np.float64) + 0.5
if len(sys.argv) > 3:
    mask = nb.load(sys.argv[3])
    if mask.shape != im.shape or not np.allclose(mask.affine, im.affine, atol=1e-6):
        raise SystemExit(f'{sys.argv[3]}: not on the grid of {src}')
    y = np.where(np.asanyarray(mask.dataobj) > 0, y, 0.0)
slope = y[y > 0].max() / np.iinfo(np.int16).max
data = np.round(y / slope)
if data.min() < np.iinfo(np.int16).min:
    raise SystemExit(f'{src}: {y.min():g} does not fit in int16 with scl_slope {slope:g}')
hdr = im.header.copy()
hdr.set_data_dtype(np.int16)
nii = nb.Nifti1Image(data.astype(np.int16), im.affine, hdr)
nii.header.set_slope_inter(slope, 0.0)
nii.header.set_sform(im.affine, 5)
nii.header.set_qform(im.affine, 5)
nii.header.set_xyzt_units(xyz='mm')
nii.to_filename(out)
