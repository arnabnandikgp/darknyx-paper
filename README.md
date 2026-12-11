# Darknyx paper

*Darknyx: Attested Private Order Matching with Proof-Enforced Pairwise Settlement* by Arnab Nandi.

- [arXiv upload ZIP](darknyx-arxiv-v1.zip) contains the LaTeX and ancillary benchmark files for version 1.
- [Preprint PDF](darknyx-preprint-v1.pdf) is the locally checked rendering of that source.
- [Standard manuscript PDF](darknyx.pdf) is the branded working draft.
- [Submission metadata](arxiv-metadata.txt) has the title, author, primary category, and abstract for the arXiv form.
- [Editable source](source/darknyx-preprint.tex) and [benchmark supplement](source/anc/README.md) are extracted from the upload ZIP.

Upload `darknyx-arxiv-v1.zip` in arXiv's **Add Files** step and select
`darknyx-preprint.tex` as the main file. Review arXiv's generated PDF and the
ancillary file listing before final submission.

Run this command to recalculate the evaluation tables from the sanitized records.

```sh
python3 source/anc/verify_results.py
```
# darknyx-paper
