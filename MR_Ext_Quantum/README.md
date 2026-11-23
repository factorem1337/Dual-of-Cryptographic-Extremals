# Generating the extremal correlations and corresponding dual polytope vertices

## Prerequisite Packages in Python: [`pycdd`](https://pycddlib.readthedocs.io/en/latest/quickstart.html), `numpy`, `pandas`, `seaborn`, `matplotlib`

### The python code in `mr_extreme_and_dual_generator.py` generates the MR-Q-Ext correlations and the vertices of the dual face corresponding to each of the extremal points. It also produces the scatterplot of vertex counts for the pair of parameter values $\delta_2,\delta_3$ which is saved as `vertex_count.png`. In the end, this code also produces $101$ data files named `datan.csv`, $n\in[101]$ which contain the $\delta_2, \delta_3$ values and the vertices of the polytope as mathematica arrays. These files must be moved to a subdirectory named `SDPdata`. This will be used for calculating certficates of each of the functionals. 

### !!!!! If on linux, directly use the command `bash run.sh` in the linux terminal. 

# Generation of Certificate

### We used Mathematica 14 to generate the certificates, the mathematica code requires Parallelisation capabilities. We have also used some functions which might not be available in older versions of Mathematica. Example, SemidefiniteOptimization was built in in Mathematica 12 and above. Hence use subsequent code with appropriate modification if mathemtica version $<13$.  

## Prerequisite Packages in Mathematica 14: [`NCAlgebra 6.0.0`](https://github.com/NCAlgebra/NC), additionally used [`MOSEK`](https://www.mosek.com/) as the solver for SDPs

### The mathematica notebook named `NullifierInference.nb` creates the nullifier sequence at the Level $1+A+B+AB+AA'B+ABB'$ of NPA hierarchy using the qubit implementation of MR-Q-Ext. These are tested against a small batch of data points in `test.py` to see if certificate is being generated using the algebraic nullifiers corresponding to the qubit ones. Some primitive code for solving the certificate codes can be found in the the `NullifierInference.nb` files.

### The mathematica notebook named `dual_certificate.nb` does the certification part, first all the necessary functions are defined then we initialise parallisation so as to use the maximum available computational resource. The existance of certificate is checked in batches, in a given batch, we pick 10 consecutive files from the `SDPdata` directory and find certificate at each corner of the polygon for each pair of $\delta_2, \delta_3$ values. For a sample of about $10^6$ MR-Q-Ext, we have about $5.5\times 10^6$ corners. Out of these, Certifications failed at about $6.53\times 10^3$ corners, out of these a mojority of failures can be attributed to insufficiency of NPA level, problems arising due to numerical imprecision in calculating the vertices and then in the SDP solver. The results are saved in mathematica `.mx` format in the directory named `resultdata` and failures are collected in the file named `badoutputs.mx` in the same subdirectory.
