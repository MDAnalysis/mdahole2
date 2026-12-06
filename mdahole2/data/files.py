"""
Location of data files
======================

Use as ::

    from mdahole2.data.files import *

"""

__all__ = [
    "MDANALYSIS_LOGO",  # example file of MDAnalysis logo
]

from importlib import resources

_data_ref = resources.files("mdahole2.data")

MDANALYSIS_LOGO = (_data_ref / "mda.txt").as_posix()
