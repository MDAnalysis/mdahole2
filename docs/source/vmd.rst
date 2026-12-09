===================
Using HOLE with VMD
===================

.. currentmodule:: mdahole2.analysis.hole


The :program:`sos_triangle` program that is part of HOLE_ can write an input
file for VMD_ to display a triangulated surface of the pore found by
:program:`hole`. This functionality is available with the
:meth:`HoleAnalysis.create_vmd_surface` method
[#create_vmd_surface_function]_. For an input trajectory MDAnalysis writes a
*trajectory* of pore surfaces that can be animated in VMD together with the
frames from the trajectory.

.. figure:: _static/images/hole_vmd_surface.png
   :alt: HOLE pore surface of gramicidin A in VMD at three frames
   :width: 100%

   Pore surface of the example trajectory ``MULTIPDB_HOLE`` (gramicidin A)
   in VMD at frames 0, 5 and 10, with the front half of the channel hidden.
   The surface is red where the pore is too narrow for a water molecule,
   green where one water molecule fits and blue where it is at least twice
   as wide. Change the colors with the ``no_water_color``,
   ``one_water_color`` and ``double_water_color`` keywords of
   :meth:`~HoleAnalysis.create_vmd_surface`.

.. raw:: html

   <video controls loop muted autoplay playsinline width="400"
          src="_static/videos/hole_vmd_surface.mp4"
          aria-label="Animated HOLE pore surface of gramicidin A in VMD">
   </video>

The movie shows the pore surface of the example trajectory following the
11 frames of the trajectory as VMD plays it.


Analyzing a full trajectory
---------------------------

To analyze a full trajectory and write pore surfaces for all frames to file
:file:`hole_surface.vmd`, use ::

    import MDAnalysis as mda
    from mdahole2.analysis import HoleAnalysis

    # load example trajectory MULTIPDB_HOLE
    from MDAnalysis.tests.datafiles import MULTIPDB_HOLE

    u = mda.Universe(MULTIPDB_HOLE)

    with HoleAnalysis(u) as h2:
        h2.run()
        h2.create_vmd_surface(filename="hole_surface.vmd")

In VMD, open the Tcl console (:menuselection:`Extensions --> Tk Console`),
load the same trajectory, load the surface trajectory and play it:

.. code-block:: tcl

   # load the trajectory (here the example multi-frame PDB file)
   mol new 1grm_elNemo_mode7.pdb waitfor all
   # load the HOLE surfaces; the surface follows the frame shown
   source hole_surface.vmd
   # play the trajectory
   animate forward

If you only want to *subsample the trajectory* and only show the surface at
specific frames then you can either load the trajectory with the same
subsampling into VMD or create a subsampled trajectory.


Creating subsampled HOLE surface
--------------------------------

For example, if we want to start displaying at frame 1 (i.e., skip frame
0), stop at frame 7, and only show every other frame (step 2) then the HOLE
analysis will be ::

    with HoleAnalysis(u) as h2:
        h2.run(start=1, stop=9, step=2)
        h2.create_vmd_surface(filename="hole_surface_subsampled.vmd")

The commands produce the file ``hole_surface_subsampled.vmd`` that can be
loaded into VMD.

.. Note::

   Python (and MDAnalysis) stop indices are *exclusive* so the parameters
   ``start=1``, ``stop=9``, and ``step=2`` will analyze frames 1, 3, 5, 7.

.. _Loading-a-trajectory-into-VMD-with-subsampling:

Loading a trajectory into VMD with subsampling
----------------------------------------------

Load your system into VMD. This can mean to load the topology file with
:menuselection:`File --> New Molecule` and adding the trajectory with
:menuselection:`File --> Load Data into Molecule` or just :menuselection:`File
--> New Molecule`.

When loading the trajectory, subsample the frames by setting parametes in in
the :guilabel:`Frames` section. Select *First: 1*, *Last: 7*, *Stride: 2*. Then
:guilabel:`Load` everything.

.. Note::

   VMD considers the stop/last frame to be *inclusive* so you need to typically
   choose one less than the ``stop`` value that you selected in MDAnalysis.

Then load the surface trajectory:

.. code-block:: tcl

   source hole_surface_subsampled.vmd

You should see a different surface for each frame in the trajectory.
[#vmd_extra_frame]_


Creating a subsampled trajectory
--------------------------------

Instead of having VMD subsample the trajectory as described in
:ref:`Loading-a-trajectory-into-VMD-with-subsampling` we can write a subsampled
trajectory to a file. Although it requires more disk space, it can be
convenient if we want to visualize the system repeatedly.

The example trajectory comes as a multi-PDB file so we need a suitable topology
file. If you already have a topology file such as a PSF, TPR, or PRMTOP file
then skip this step. We write frame 0 as a PDB :file:`frame0.pdb` (which we
will use as the topology in VMD)::

    u.atoms.write("frame0.pdb")

Then write the actual trajectory in a convenient format such as TRR (or
DCD). Note that we apply the same slicing (``start=1``, ``stop=9``, ``step=2``)
to the trajectory itself and then use it as the value for the ``frames``
parameter of :meth:`AtomGroup.write<MDAnalysis.core.groups.AtomGroup.write>`
method::

    u.atoms.write("subsampled.trr", frames=u.trajectory[1:9:2])

This command creates the subsampled trajectory file :file:`subsampled.trr` in
TRR format.

In VMD we load the topology and the trajectory and then load the surface. In
our example we have a PDB file (:file:`frame0.pdb`) as topology so we need to
remove the first frame [#vmd_extra_frame]_ (skip the "trim" step below if you
are using a true topology file such as PSF, TPR, or PRMTOP). To keep this
example compact, we are using the tcl command line interface in VMD_
(:menuselection:`Extensions --> Tk Console`) for loading and trimming the
trajectory; you can use the menu commands if you prefer.

.. code-block:: tcl

   # load topology and subsampled trajectory
   mol load pdb frame0.pdb trr subsampled.trr

   # trim first frame (frame0) -- SKIP if using PSF, TPR, PRMTOP
   animate delete beg 0 end 0

   # load the HOLE surface trajectory
   source hole_surface_subsampled.vmd

You can now animate your molecule together with the surface and render it.


Long trajectories
-----------------

The surface file holds every triangle of every frame, so for long
trajectories it can get large, and VMD keeps all of it in memory. There are
two ways to keep it small.

Make a surface for only every n-th analysed frame with ``step``::

    with HoleAnalysis(u) as h2:
        h2.run()
        h2.create_vmd_surface(filename="hole_surface.vmd", step=10)

Load the full trajectory in VMD as before. Frames 0, 10, 20, ... show a
surface; the frames in between show none.

Or write each frame's surface to its own file with ``per_frame=True``::

    with HoleAnalysis(u) as h2:
        h2.run()
        h2.create_vmd_surface(filename="hole_surface.vmd", per_frame=True)

This creates a folder next to :file:`hole_surface.vmd`, named after the
trajectory and the current date and time (e.g.
:file:`1grm_elNemo_mode7_20261207-153000_surfaces`), with one file per frame.
:file:`hole_surface.vmd` is then a small script that reads only the surface
of the frame shown in VMD. It is loaded the same way, in the Tcl console:

.. code-block:: tcl

   # load the trajectory
   mol new 1grm_elNemo_mode7.pdb waitfor all
   # load the HOLE surfaces; each frame's surface is read when it is shown
   source hole_surface.vmd
   # play the trajectory
   animate forward

VMD then needs much less memory, while the files on disk are about as large
as one big file. Keep the folder next to :file:`hole_surface.vmd`, e.g. zip
both together to share them. ``step`` and ``per_frame`` can be combined.


.. _HOLE: http://www.holeprogram.org
.. _VMD: https://www.ks.uiuc.edu/Research/vmd/


.. rubric:: Footnotes

.. [#create_vmd_surface_function] If you use the :class:`hole` class to run
              :program:`hole` on a single PDB file then you can use
              :func:`mdahole2.analysis.utils.create_vmd_surface`
              function to manually run :program:`sph_process` and
              :program:`sos_triangle` on the output files andcr eate a surface
              file.

.. [#vmd_extra_frame] If you loaded your system in VMD_ from separate topology
              and trajectory files and the topology file contained coordinates
              (such as a PDB or GRO) file then your trajectory will have an
              extra initial frame containing the coordinates from your topology
              file. Delete the initial frame with :menuselection:`Molecule -->
              Delete Frames` by setting *First* to 0 and *Last* to 0 and
              selecting :guilabel:`Delete`.
