=====
Usage
=====

This toolkit contains the tools to interface with HOLE_
:cite:p:`Smart1993,Smart1996` to analyse an ion channel pore or transporter
pathway :cite:p:`Stelzl2014`.

Finding your hole executable
----------------------------

``mdahole2`` is a Python package that interfaces with the HOLE_ program.
This necessitates having a HOLE executable on your system. 
``mdahole2`` will be able to automatically find your executable if it is in your ``PATH``,
i.e. if it can be discovered by calling ``which hole``.
This should be the case for the vast majority of installations
through the recommended pathway of ``conda-forge``.

However, if you have installed HOLE_ through a nonstandard pathway,
then you will need to specify a path to your ``hole`` executable like so::

    from MDAnalysis.tests.datafiles import PDB_HOLE
    from mdahole2.analysis import hole

    profiles = hole(PDB_HOLE, executable='/path/to/hole')

For example, if you installed HOLE from the original source, the executable
may be in your home directory, e.g. a path such as ``~/hole2/exe/hole``.

On **Windows** there is no ``conda-forge`` package, so you need to compile
HOLE_ yourself (see the `HOLE installation instructions`_). The executables
are then called ``hole.exe``, ``sph_process.exe`` and ``sos_triangle.exe``.
Either add their directory to your ``PATH`` or specify the full path as a
raw string::

    profiles = hole(PDB_HOLE, executable=r'C:\hole2\exe\hole.exe')

:class:`HoleAnalysis` finds ``sph_process.exe`` and ``sos_triangle.exe``
automatically if they are in the same directory as ``hole.exe``.

Throughout the rest of this documentation, we will assume that your executable
is in your ``PATH``, and will not specify a different path.


Using HOLE on a PDB file
------------------------

Use the ``hole`` function to run `HOLE`_ on a single PDB file. For example::

    from MDAnalysis.tests.datafiles import PDB_HOLE
    from mdahole2.analysis import hole

    profiles = hole(PDB_HOLE)
    # to create a VMD surface of the pore
    hole2.create_vmd_surface(filename='hole.vmd')

``profiles`` is a dictionary of HOLE profiles, indexed by the frame number. If
only a PDB file is passed to the function, there will only be one profile at
frame 0. You can visualise the pore by loading your PDB file into VMD, and in
:menuselection:`Extensions --> Tk Console`, type::

    source hole.vmd

You can also pass a DCD trajectory with the same atoms in the same order as
your PDB file with the ``dcd`` keyword argument. In that case, ``profiles``
will contain multiple HOLE profiles, indexed by frame.

The HOLE program will create some output files:

    * an output file (default name: hole.out)
    * an sphpdb file (default name: hole.sph)
    * a file of van der Waals' radii
      (if not specified with ``vdwradii_file``. Default name: simple2.rad)
    * a symlink of your PDB or DCD files (if the original name is too long)
    * the input text (if you specify ``infile``)

By default (`keep_files=True`), these files are kept. If you would like to
delete the files after the function is wrong, set `keep_files=False`. Keep in
mind that if you delete the sphpdb file, you cannot then create a VMD surface.


Using HOLE on a trajectory
--------------------------

You can also run HOLE on a trajectory through the :class:`HoleAnalysis`
class. This behaves similarly to the ``hole`` function, although
arguments such as ``cpoint`` and ``cvect`` become runtime arguments for
the :meth:`~HoleAnalysis.run` function.

The class can be set-up and run like a normal MDAnalysis analysis class::

    import MDAnalysis as mda
    from MDAnalysis.tests.datafiles import MULTIPDB_HOLE
    from mdahole2.analysis import HoleAnalysis

    u = mda.Universe(MULTIPDB_HOLE)

    ha = HoleAnalysis(u)
    ha.run()
    ha.create_vmd_surface(filename='hole.vmd')

The VMD surface created by the class updates the pore for each frame of the
trajectory. Use it as normal by loading your trajectory in VMD and sourcing the
file in the Tk Console.

You can access the actual profiles generated in the ``results`` attribute::

    print(ha.results.profiles)

Again, HOLE writes out files for each frame. If you would
like to delete these files after the analysis, you can
call :meth:`~HoleAnalysis.delete_temporary_files`::

    ha.delete_temporary_files()

Alternatively, you can use HoleAnalysis as a context manager that deletes
temporary files when you are finished with the context manager::

    with HoleAnalysis(u) as h2:
        h2.run()
        h2.create_vmd_surface()


Running in parallel
~~~~~~~~~~~~~~~~~~~

HOLE analyses every frame on its own, so the frames of a trajectory can be
shared between several workers. Choose a ``backend`` and the number of
workers with ``n_workers`` when calling :meth:`~HoleAnalysis.run`::

    ha = HoleAnalysis(u)
    ha.run(backend='multiprocessing', n_workers=4)

The ``'dask'`` backend is also supported if :mod:`dask` is installed. The
results are the same as for a serial run.

Each worker runs one HOLE process at a time. HOLE uses a single CPU core, so
there is little gain from using more workers than the number of physical
cores. Starting the workers takes a few seconds, so running in parallel pays
off most for trajectories with many frames.

On Windows and macOS, new processes are started by importing your script
again, so the code that runs the analysis must be protected by an
``if __name__ == '__main__':`` block when run as a script.


Using HOLE with VMD
-------------------

To display the pore surface in VMD_, together with your trajectory, see
:doc:`vmd`.


.. _HOLE: http://www.holeprogram.org
.. _VMD: https://www.ks.uiuc.edu/Research/vmd/
.. _`HOLE installation instructions`:
   https://github.com/osmart/hole2/blob/master/INSTALL.md


.. rubric:: References

.. footbibliography::
