"""Write a tissue probability map of tpl-RESILIENT from the authors' file on OSF.

The authors' probability maps (revision 1 of 2021-02-17, https://osf.io/u4gtw/) are float64
images whose three tissues sum to at most 1. The copies TemplateFlow took in September 2021
had each map stretched to (x - min) / max, so the three maps no longer summed to 1 (up to
1.09 where gray matter was stretched most).

This script stores the authors' values as float32. Grid and affine follow the authors' file;
the sform and qform carry code 5 (template).

Usage: python copy_probseg.py OSF_PROBSEG OUT_FILE
e.g.   python copy_probseg.py tpl-RESILIENT_cohort-1_desc-GM_probseg.nii.gz \
           cohort-1/tpl-RESILIENT_cohort-1_desc-GM_probseg.nii.gz
"""

import sys

import nibabel as nb
import numpy as np

src, out = sys.argv[1:3]
im = nb.load(src)
hdr = im.header.copy()
hdr.set_data_dtype(np.float32)
nii = nb.Nifti1Image(im.get_fdata(dtype=np.float64).astype(np.float32), im.affine, hdr)
nii.header.set_slope_inter(1.0, 0.0)
nii.header.set_sform(im.affine, 5)
nii.header.set_qform(im.affine, 5)
nii.header.set_xyzt_units(xyz='mm')
nii.to_filename(out)
