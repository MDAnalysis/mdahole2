# Compiling mdahole2's Documentation

The docs for this project are built with [Sphinx](https://www.sphinx-doc.org/)
using the [MDAnalysis Sphinx theme](https://github.com/MDAnalysis/mdanalysis-sphinx-theme).
To compile the docs, first install the documentation dependencies, either with conda

```bash
conda env update --name mdahole2 --file docs/requirements.yaml
```

or with pip

```bash
pip install -e ".[doc]"
```


Once installed, you can use the `Makefile` in this directory to compile static HTML pages by
```bash
make html
```

The compiled docs will be in the `_build` directory and can be viewed by opening `index.html` (which may itself 
be inside a directory called `html/` depending on what version of Sphinx is installed).


The documentation is published to https://www.mdanalysis.org/mdahole2/ by the
`docs` GitHub Actions workflow. Pull requests are built on
[Read the Docs](https://readthedocs.org/) with the configuration in
`readthedocs.yaml` in the top level of the repository.

Read the Docs uses the conda environment in `docs/requirements.yaml`, so any
additional dependencies needed to build the docs (e.g. for `autodoc`) must be
added there.

