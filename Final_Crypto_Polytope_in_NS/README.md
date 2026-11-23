## All code in this directory requires [polymake 4.15](https://polymake.org)

# Cryptographic Sets under No signalling constraints

### There are three directories which contain the code for generating the set correlations which have the desired properties (of producing maximal randomness or keyrate $1$). We use the notation for any probability distribution as follows

$
\begin{aligned}
x_1 &= p(00|A_1B_1) \quad &x_2 = p(01|A_1B_1) \quad &x_3 = p(10|A_1B_1) \quad &x_4 = p(11|A_1B_1) \\
x_5 &= p(00|A_1B_2) \quad &x_6 = p(01|A_1B_2) \quad &x_7 = p(10|A_1B_2) \quad &x_8 = p(11|A_1B_2) \\
x_9 &= p(00|A_2B_1) \quad &x_{10} = p(01|A_2B_1) \quad &x_{11} = p(10|A_2B_1) \quad &x_{12} = p(11|A_2B_1) \\
x_{13} &= p(00|A_2B_2) \quad &x_{14} = p(01|A_2B_2) \quad &x_{15} = p(10|A_2B_2) \quad &x_{16} = p(11|A_2B_2) \\ 
\end{aligned}
$
### All the distributions must satisfy the normalisation and the no signalling constraints:

Normalisation Constraints: 

$
\sum_{i=1}^{4} x_i = 1, \quad \sum_{i=5}^8 x_i = 1, \sum_{i=9}^{12} x_i = 1, \quad \sum_{i=13}^{16} x_i = 1 
$ 

Nosignalling constraints:

$
x_1 + x_2 - x_5 - x_6 = 0, \quad x_1 + x_3 - x_9 - x_{11} = 0, \quad x_9 + x_{10} - x_{13} - x_{14} = 0, \quad x_5 + x_{7} - x_{13} - x_{15}=0 \\
x_3 + x_4 - x_7 - x_8 = 0, \quad x_2 + x_4 - x_{10} - x_{12} = 0, \quad x_{11} + x_{12} - x_{15} - x_{16} = 0, \quad x_6 + x_{8} - x_{14} - x_{16}=0 \\
$

The basic methodology is outlined in the sections below. 

## Set of no signalling correlations generating keyrate $1$

#### All files described here are inside the K1+NS directory

### For such distributions, we must fix $x_5 = x_8 = \frac{1}{2}$ and $x_6 = x_7 = 0$. These equations along with the nosignalling constraints in the polymake format are listed in `equations.txt`. Addionally we want all $0<=x_i<=1$, these inequalities are listed in `inequalities.txt`. The `polytope.poly` programs takes these two files as input and computes the vertices of the polytope formed. The `polytope.poly` program prints inequalities, equations [in the output, for the equations segment the >= must be read as ==, we have printed these using `print_constraints` (which puts >= instead of ==) as sanity check to ensure that the constarints were input properly] and outputs the vertices which are quantities of interest. The output is saved in `K1+NS.txt` and the vertices are poresented neatly in `K1_NS_vertices.txt` file. 

## Set of no signalling correlations generating maximum randomness and keyrate $1$

#### All files described here are inside the MR+K1+NS directory

### For such distributions, we must fix $x_i = \frac{1}{4} \ \forall i\in [4]$, $x_5 = x_8 = \frac{1}{2}$ and $x_6 = x_7 = 0$. Similar to the K1 case, all equations are listed in `equations.txt` and the inequalities $0<=x_i<=1$, are listed in `inequalities.txt` in the standard polymake format. The `polytope.poly` programs takes these two files as input and computes the vertices of the polytope formed, the output is saved in `MR+K1+NS.txt` and the vertices are poresented neatly in `MR_K1_NS_vertices.txt` file. 

## Set of no signalling correlations generating maximum randomness

#### All files described here are inside the MR+NS directory

### For such distributions, we must fix $x_i = \frac{1}{4} \ \forall i\in [4]$. Similar to the K1 case, all equations are listed in `equations.txt` and the inequalities $0<=x_i<=1$, are listed in `inequalities.txt` in the standard polymake format. The `polytope.poly` programs takes these two files as input and computes the vertices of the polytope formed, the output is saved in `MR+NS_polytope.txt` and from which the vertices are extracted. 


