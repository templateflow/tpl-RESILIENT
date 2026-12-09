"""Write a T1 map of tpl-RESILIENT from the authors' file on OSF (https://osf.io/u4gtw/).

The authors added T1 maps for cohorts 1 to 3 on 2021-10-15, on the grid of the T1w
templates (there is none for cohort 4). Their values run from 0 to about 4.3, in seconds
(not stated by the authors; inferred from the values in gray matter, white matter and CSF).

This script reads the authors' values x and stores round(x / slope) as int16, with
scl_slope = max(x[x > 0]) / 32767 and scl_inter 0: the file reads as the authors' values
within half a step. A value that does not fit in int16 stops the script instead of wrapping.
Grid and affine follow the authors' file; the sform and qform carry code 5 (template).

Usage: python rescale_t1map.py OSF_T1MAP OUT_FILE
e.g.   python rescale_t1map.py tpl-RESILIENT_cohort-1_T1map.nii.gz \
           cohort-1/tpl-RESILIENT_cohort-1_res-1_T1map.nii.gz
"""

import sys

import nibabel as nb
import numpy as np

src, out = sys.argv[1:3]
im = nb.load(src)
x = im.get_fdata(dtype=np.float64)
slope = x[x > 0].max() / np.iinfo(np.int16).max
data = np.round(x / slope)
if data.min() < np.iinfo(np.int16).min:
    raise SystemExit(f'{src}: {x.min():g} does not fit in int16 with scl_slope {slope:g}')
hdr = im.header.copy()
hdr.set_data_dtype(np.int16)
nii = nb.Nifti1Image(data.astype(np.int16), im.affine, hdr)
nii.header.set_slope_inter(slope, 0.0)
nii.header.set_sform(im.affine, 5)
nii.header.set_qform(im.affine, 5)
nii.header.set_xyzt_units(xyz='mm')
nii.to_filename(out)
