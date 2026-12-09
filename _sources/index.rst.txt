.. mdahole2 documentation master file, created by
   sphinx-quickstart on Thu Mar 15 13:55:56 2018.
   You can adapt this file completely to your liking, but it should at least
   contain the root `toctree` directive.

Welcome to mdahole2's documentation!
====================================

:mod:`mdahole2` is an `MDAnalysis`_ `MDAKit`_ that uses the `HOLE`_ program to calculate pore 
profiles from single frames and whole trajectories. 
It provides a Python interface to the HOLE suite tools to analyze an ion channel pore or
transporter pathway as a function of time or arbitrary order parameters.

For more information, see the :doc:`getting_started` 
page. The :doc:`usage` page details how to use the MDAKit.
The :doc:`api` page details the API of the MDAKit.

When using ``mdahole2``, please cite :cite:p:`Smart1996` for the HOLE program and
:cite:p:`Stelzl2014` for the multi-frame pore analysis, as well as :cite:p:`Gowers2016` for
the MDAnalysis package.

.. _`HOLE`: https://www.holeprogram.org
.. _`MDAnalysis`: https://www.mdanalysis.org
.. _`MDAKit`: https://mdakits.mdanalysis.org


.. toctree::
   :maxdepth: 2
   :caption: Contents:

   getting_started
   usage
   vmd
   api
   references

Indices and tables
==================

* :ref:`genindex`
* :ref:`modindex`
* :ref:`search`
