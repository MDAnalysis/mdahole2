mdahole2
==============================
[//]: # (Badges)

| **Latest release** | [![Last release tag](https://img.shields.io/github/release-pre/MDAnalysis/mdahole2.svg)](https://github.com/MDAnalysis/mdahole2/releases) ![GitHub commits since latest release (by date) for a branch](https://img.shields.io/github/commits-since/MDAnalysis/mdahole2/latest)  [![Documentation status](https://github.com/MDAnalysis/mdahole2/actions/workflows/docs.yaml/badge.svg?branch=main)](https://www.mdanalysis.org/mdahole2/)|
| :------ | :------- |
| **Status** | [![GH Actions Status](https://github.com/MDAnalysis/mdahole2/actions/workflows/gh-ci.yaml/badge.svg)](https://github.com/MDAnalysis/mdahole2/actions?query=branch%3Amain+workflow%3Agh-ci) [![codecov](https://codecov.io/gh/MDAnalysis/mdahole2/branch/main/graph/badge.svg)](https://codecov.io/gh/MDAnalysis/mdahole2/branch/main)|
| **Community** | [![Powered by MDAnalysis](https://img.shields.io/badge/powered%20by-MDAnalysis-orange.svg?logoWidth=16&logo=data:image/x-icon;base64,AAABAAEAEBAAAAEAIAAoBAAAFgAAACgAAAAQAAAAIAAAAAEAIAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAJD+XwCY/fEAkf3uAJf97wGT/a+HfHaoiIWE7n9/f+6Hh4fvgICAjwAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAACT/yYAlP//AJ///wCg//8JjvOchXly1oaGhv+Ghob/j4+P/39/f3IAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAJH8aQCY/8wAkv2kfY+elJ6al/yVlZX7iIiI8H9/f7h/f38UAAAAAAAAAAAAAAAAAAAAAAAAAAB/f38egYF/noqAebF8gYaagnx3oFpUUtZpaWr/WFhY8zo6OmT///8BAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAgICAn46Ojv+Hh4b/jouJ/4iGhfcAAADnAAAA/wAAAP8AAADIAAAAAwCj/zIAnf2VAJD/PAAAAAAAAAAAAAAAAICAgNGHh4f/gICA/4SEhP+Xl5f/AwMD/wAAAP8AAAD/AAAA/wAAAB8Aov9/ALr//wCS/Z0AAAAAAAAAAAAAAACBgYGOjo6O/4mJif+Pj4//iYmJ/wAAAOAAAAD+AAAA/wAAAP8AAABhAP7+FgCi/38Axf4fAAAAAAAAAAAAAAAAiIiID4GBgYKCgoKogoB+fYSEgZhgYGDZXl5e/m9vb/9ISEjpEBAQxw8AAFQAAAAAAAAANQAAADcAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAjo6Mb5iYmP+cnJz/jY2N95CQkO4pKSn/AAAA7gAAAP0AAAD7AAAAhgAAAAEAAAAAAAAAAACL/gsAkv2uAJX/QQAAAAB9fX3egoKC/4CAgP+NjY3/c3Nz+wAAAP8AAAD/AAAA/wAAAPUAAAAcAAAAAAAAAAAAnP4NAJL9rgCR/0YAAAAAfX19w4ODg/98fHz/i4uL/4qKivwAAAD/AAAA/wAAAP8AAAD1AAAAGwAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAALGxsVyqqqr/mpqa/6mpqf9KSUn/AAAA5QAAAPkAAAD5AAAAhQAAAAEAAAAAAAAAAAAAAAAAAAAAAAAAAAAAADkUFBSuZ2dn/3V1df8uLi7bAAAATgBGfyQAAAA2AAAAMwAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAB0AAADoAAAA/wAAAP8AAAD/AAAAWgC3/2AAnv3eAJ/+dgAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA9AAAA/wAAAP8AAAD/AAAA/wAKDzEAnP3WAKn//wCS/OgAf/8MAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAIQAAANwAAADtAAAA7QAAAMAAABUMAJn9gwCe/e0Aj/2LAP//AQAAAAAAAAAA)](https://www.mdanalysis.org) |

A Python interface for the HOLE suite tools to analyze an ion channel pore or transporter pathway as a function of time or arbitrary order parameters.

mdahole2 is bound by a [Code of Conduct](https://github.com/MDAnalysis/mdahole2/blob/main/CODE_OF_CONDUCT.md).

### Installation

From conda-forge:
```
mamba install -c conda-forge mdahole2
```

In case you want to use an already installed version of [hole2](https://www.holeprogram.org/) built from [source](https://github.com/osmart/hole2) or by installing it from conda-forge (`mamba install -c conda-forge hole2`), you can use a version without `hole2` as dependency:
```
mamba install -c conda-forge mdahole2-base
```

Or install from pip:
```
pip install mdahole2
```

`mdahole2` is tested on Linux and macOS. On Windows there is no
conda-forge `hole2` package, so you need to build [hole2](https://github.com/osmart/hole2)
from source; see the [documentation](https://www.mdanalysis.org/mdahole2/).

#### From source

To build `mdahole2` from source,
we highly recommend using virtual environments.
If possible, we strongly recommend that you use
[mamba](https://mamba.readthedocs.io/) / [conda](https://docs.conda.io/en/latest/)
as your package manager.
Below we provide instructions both for `mamba` and
for `pip`.



##### With mamba

Ensure that you have [mamba](https://mamba.readthedocs.io/en/latest/installation/mamba-installation.html) installed.

Create a virtual environment and activate it:

```
mamba create --name mdahole2
mamba activate mdahole2
```

Install the development and documentation dependencies:

```
mamba env update --name mdahole2 --file devtools/conda-envs/test_env.yaml --file docs/requirements.yaml
```

Build this package from source:

```
pip install -e .
```

If you want to update your dependencies (which can be risky!), run:

```
mamba update --all
```

And when you are finished, you can exit the virtual environment with:

```
mamba deactivate
```

##### With pip

To build the package from source, run:

```
pip install -e .
```

If you want to create a development environment, install
the dependencies required for tests and docs with:

```
pip install -e ".[test,doc]"
```

### Copyright

The mdahole2 source code is hosted at https://github.com/MDAnalysis/mdahole2
and is available under the Lesser GNU Public Licence, v2.1 or any higher version
(see the file [LICENSE](https://github.com/MDAnalysis/mdahole2/blob/main/LICENSE)).

Copyright (c) 2022-2026, The MDAnalysis Development Team and all contributors
                    listed in the file AUTHORS


#### Acknowledgements
 
Project based on the 
[MDAnalysis Cookiecutter](https://github.com/MDAnalysis/cookiecutter-mda) version 0.1.
Please cite [MDAnalysis](https://github.com/MDAnalysis/mdanalysis#citation) when using mdahole2 in published work.
