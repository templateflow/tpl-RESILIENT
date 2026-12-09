# RESILIENT: age-specific adult rat brain MRI templates and tissue probability maps

Average in vivo MRI templates of the brain of male Sprague-Dawley rats at 3, 5, 11 and 17 months,
from the longitudinal RESILIENT study at King's College London (MacNicol et al., 2022): for each
age, a T1-weighted average of MP2RAGE scans, a brain mask, tissue probability maps and tissue
labels, and for the first three ages a T1 map. The authors distribute them in Eilidh MacNicol's OSF
project https://osf.io/u4gtw/ (doi:10.17605/OSF.IO/U4GTW). Each age is a cohort of this template,
with its own folder (`cohort-<N>/`) and its own coordinates. The templates were registered to the
Waxholm Space reference, WHS in TemplateFlow, to carry its atlas to them.

## Participants

The RESILIENT study followed 72 male Sprague-Dawley rats (Charles River, UK) through up to four
scanning sessions, at 3, 5, 11 and 17 months old. After the first scan, 24 rats lived with
environmental enrichment and dietary restriction (EEDR); of the controls, 24 served "for resource
generation" and 24 for testing. The templates average the EEDR rats and the resource-generation
controls.

| Cohort | Age | Age (weeks) | Rats, paper (EEDR + resource generation) | Rats, authors' files of February 2021 |
|---|---|---|---|---|
| 1 | 3 months | 11.86 to 14.43 | 48 (24 + 24) | 48 |
| 2 | 5 months | 21.86 to 24.43 | 48 (24 + 24) | 48 |
| 3 | 11 months | 48.86 to 51.43 | 39 (23 + 16) | 40 |
| 4 | 17 months | 71.86 to 74.14 | 30 (21 + 9) | 31 |

The ages in weeks come from the authors' `template_description.json`; the paper gives months only.
For cohorts 3 and 4, the authors' files of February 2021, which TemplateFlow holds, give 40 and 31
rats; the paper and the authors' revision of October 2021 give 39 and 30. No source says which
count the averages include, so `tpl-RESILIENT_cohorts.tsv` gives no sample size for these two.

The rats were scanned under isoflurane in a 9.4 T Bruker Biospec with a four-channel receive coil:
3D MP2RAGE, TR 9000 ms, inversion times 900 and 3500 ms, flip angles 7° and 9°, TE 2.695 ms,
matrix 160 × 160 × 128, 0.19 mm isotropic voxels, with an ultra-short echo reference scan to
combine the coil channels.

## Methods

Each scan was processed with QUIT 2.0.2 (Wood, 2018), whose `qi_mp2rage` gives a T1 map and a T1w
image "inherently corrected for B1 field inhomogeneity". The authors do not say which MP2RAGE
image this is; its values, from about -0.5 to 0.28, fit a uniform image, bounded to -0.5 to 0.5
(Marques et al., 2010), but this is an inference.

Within each session, the T1w images were averaged into a template with ANTs (Avants et al., 2010);
no source gives the ANTs version or parameters. Each template was registered with `antsRegistration`
(Avants et al., 2011a) to the Waxholm Space reference (Papp et al., 2014), an ex vivo MRI of a
Sprague-Dawley rat. Non-brain tissue was removed with a modified artsBrainExtraction (MacNicol et
al., 2021), of NiPreps' nirodents, with the Waxholm reference as target instead of the default
Fischer344 template and without denoising or non-uniformity correction. The brain-extracted T1w is
the T1w times the brain mask.

The tissue labels come from the Waxholm Space atlas, third edition (Osen et al., 2019), whose
regions the authors "categorized as GM (1), WM (2), or cerebrospinal fluid (CSF; 3)", leaving out
"regions with non-homogeneous tissue compositions". The region lists of Eilidh MacNicol's script
`scripts/cerebrum_dseg.py`, in TemplateFlow's tpl-WHS, hold 46 gray matter structures, 22 white
matter structures and the ventricular system, of the forebrain and midbrain (two of them, the medial
lemniscus and the periaqueductal gray, reach a little into the pons), and nothing of the cerebellum.
The labels were carried to each template through its registration; they cover 68% of the brain mask
and stop about 6.5 mm short of its posterior end. They are a tissue map, not an atlas:
`desc-tissues_dseg` in TemplateFlow 2.0 (formerly `atlas-WHS_desc-Cerebrum3TissueLabels_dseg`).

The probability maps answer a problem of existing rat maps, which "generated inaccurate gray matter
probabilities in subcortical structures, particularly the thalamus". Each rat's brain was segmented
with Atropos (Avants et al., 2011b) from its T1w image, with the weight of the labels minimized:
they set the initial Gaussian mixture model, and the intensities drove the segmentation to
convergence, so that probabilities reach the parts of the brain mask that the labels leave out. The
segmentations were carried to the session template and averaged. The three maps sum to at most 1,
and to 1 (within 0.001) in 89% to 93% of the brain mask, but they do not follow the mask: 23,000 to
29,000 voxels outside it carry probabilities, and 6,000 to 16,000 voxels inside it carry none.

The paper releases T1 map templates, which, the authors suggest, "can be used as pseudo-T2w
templates". The authors added T1 maps of cohorts 1 to 3 on 2021-10-15, on the grid of the T1w
templates (none for cohort 4). Their values (medians about 1.76 in the gray matter labels, 1.4 to
1.5 in white matter, 2.1 in CSF) are in seconds by inference: the authors give no unit. They do not
describe how the T1 map templates were made, and added them on the day of their "second generation
templates (created from T1w and T1map images)", which TemplateFlow does not use.

## Files

The images come from revision 1 (2021-02-17) of the authors' files in Eilidh MacNicol's OSF project
(https://osf.io/u4gtw/), the T1 maps from their files of 2021-10-15. The copies TemplateFlow made in
September 2021 had wrapped T1w values, all-zero brain-extracted T1w images, and probability maps
stretched one by one to a maximum of 1, so that the three summed to up to 1.09. In December 2026 the
T1w images and probability maps were written again from the authors' files, and the T1 maps added
(`scripts/`, `CHANGES`):

- T1w: the authors' values plus 0.5 (0 to at most 0.78), as int16 with `scl_slope` the maximum over
  32767 and `scl_inter` 0, so they read as the authors' values plus 0.5 within 1.2e-05. The
  brain-extracted T1w holds the same inside the authors' brain mask and 0 outside.
- T1 maps: the authors' values, stored the same way (within 6.6e-05).
- Probability maps: the authors' values, as float32.

The brain masks and tissue labels already held the authors' voxels and keep them, the masks as uint8
and the tissue labels as unscaled int16 (they were uint8; `scripts/set_storage.py`). All images
now carry NIfTI sform and qform codes 5 (template), not 4 (MNI152). The cohorts share one `res-1`
resolution, 160 × 160 × 128 voxels of 0.19 mm; in `template_description.json` it has the origin of
cohort 1, and cohorts 2 to 4 give their own. Their coordinates do not match those of Waxholm Space:
the centroids of their brain masks lie 4 to 5 mm from that of tpl-WHS along y. The authors' revision
of October 2021 (second-generation T1w of cohorts 1 and 2, new probability maps) is not used: it has
no brain mask, and its probability maps extend about 100,000 voxels beyond the masks of revision 1.

| Files (in `cohort-<N>/`) | Content |
|---|---|
| `res-1` `T1w`, `desc-brain_T1w` | The T1w average of the cohort, whole and brain-extracted |
| `res-1` `desc-brain_mask` | Brain mask |
| `res-1` `label-{CSF,GM,WM}_probseg` | Tissue probability maps |
| `res-1` `desc-tissues_dseg` | Tissue labels: 1 gray matter, 2 white matter, 3 CSF (`tpl-RESILIENT_desc-tissues_dseg.tsv`) |
| `res-1` `T1map` | T1 map (cohorts 1 to 3) |

## License

CC BY 4.0 (`CC-BY-4.0`, in `LICENSE`, the license file of the authors' OSF project): the templates
"are available under a Creative Commons Attribution 4.0 license from the open science framework
(osf.io/U4GTW) and TemplateFlow" (MacNicol et al., 2022).

## References

- Avants BB, Yushkevich P, Pluta J, Minkoff D, Korczykowski M, Detre J, Gee JC (2010). The optimal
  template effect in hippocampus studies of diseased populations. NeuroImage 49(3):2457-2466.
  https://doi.org/10.1016/j.neuroimage.2009.09.062
- Avants BB, Tustison NJ, Song G, Cook PA, Klein A, Gee JC (2011a). A reproducible evaluation of
  ANTs similarity metric performance in brain image registration. NeuroImage 54(3):2033-2044.
  https://doi.org/10.1016/j.neuroimage.2010.09.025
- Avants BB, Tustison NJ, Wu J, Cook PA, Gee JC (2011b). An open source multivariate framework for
  n-tissue segmentation with evaluation on public data. Neuroinformatics 9(4):381-400.
  https://doi.org/10.1007/s12021-011-9109-y
- MacNicol E, Ciric R, Kim E, Di Censo D, Cash D, Poldrack RA, Esteban O (2021). Atlas-based brain
  extraction is robust across rat MRI studies. 2021 IEEE 18th International Symposium on Biomedical
  Imaging (ISBI):312-315. https://doi.org/10.1109/ISBI48211.2021.9433884
- MacNicol E, Wright P, Kim E, Brusini I, Esteban O, Simmons C, Turkheimer FE, Cash D (2022).
  Age-Specific Adult Rat Brain MRI Templates and Tissue Probability Maps. Front Neuroinform
  15:669049. https://doi.org/10.3389/fninf.2021.669049
- Marques JP, Kober T, Krueger G, van der Zwaag W, Van de Moortele P-F, Gruetter R (2010). MP2RAGE,
  a self bias-field corrected sequence for improved segmentation and T1-mapping at high field.
  NeuroImage 49(2):1271-1281. https://doi.org/10.1016/j.neuroimage.2009.10.002
- Osen KK, Imad J, Wennberg AE, Papp EA, Leergaard TB (2019). Waxholm Space atlas of the rat brain
  auditory system: Three-dimensional delineations based on structural and diffusion tensor magnetic
  resonance imaging. NeuroImage 199:38-56. https://doi.org/10.1016/j.neuroimage.2019.05.016
- Papp EA, Leergaard TB, Calabrese E, Johnson GA, Bjaalie JG (2014). Waxholm Space atlas of the
  Sprague Dawley rat brain. NeuroImage 97:374-386. https://doi.org/10.1016/j.neuroimage.2014.04.001
- Wood TC (2018). QUIT: QUantitative Imaging Tools. J Open Source Softw 3(26):656.
  https://doi.org/10.21105/joss.00656
