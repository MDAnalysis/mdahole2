__all__ = [
    "DCD",
    "PDB_HOLE",
    "MULTIPDB_HOLE",
]

from importlib import resources

_data_ref = resources.files('mdahole2.tests') / 'data'

PDB_HOLE = (_data_ref / '1grm_single.pdb').as_posix()
MULTIPDB_HOLE = (_data_ref / '1grm_elNemo_mode7.pdb.bz2').as_posix()
DCD = (_data_ref / 'adk_dims.dcd').as_posix()

del resources