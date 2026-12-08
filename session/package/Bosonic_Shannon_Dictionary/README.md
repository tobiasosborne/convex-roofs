# The bosonic dictionary for quantum convex roofs

The PDF contains the measure-to-condensate correspondence, a certified finite-level algorithm for continuous costs, the Schur observable for entanglement of formation, the lift of local instruments, and a harmonic spectral limit for a two-qubit model. Sections 06–09 give the worked calculation.

## Reproduce the spectrum

Python 3 with NumPy and SciPy is sufficient. From this directory run

    python formation_fluctuations.py > spectrum.csv

Optional positional arguments specify the boson numbers. The default run goes up to 65,536. The script prints oscillator predictions to standard error. The first excitation reported is the difference of the centroids of the two lowest doublets. The squared distance to the nearer minimum is averaged in the ground doublet. The Schur bias subtracts one half of log base two of the boson number. The empirical-entropy bias is uncentered. The spectra are floating-point computations.

## Rebuild the figure and note

The plot also needs Matplotlib. The TeX source uses XeTeX, the P052 text font and Latin Modern Math.

    python plot_fluctuations.py
    tectonic Bosonic_Shannon_Dictionary.tex
