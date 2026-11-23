import numpy as np
import itertools
from pprint import pprint
import cdd
import cdd.gmp
from fractions import Fraction
import pandas as pd 
import seaborn as sns
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def to_fraction(x):
    return Fraction(x).limit_denominator()

vectorized_fraction = np.vectorize(to_fraction)

def valid_angle_pair_generator():

    rng = np.random.default_rng()
    vs1 = rng.uniform(0,np.pi/2)
    vs2 = rng.uniform(0,np.pi/2-vs1)

    return(vs1,vs2)

def inequality_gen(i,j,k,l,δ2,δ3):

    p1coeff = i-l*(1/np.cos(δ2))-k*np.tan(δ2)
    p2coeff = j-k*np.cos(δ2+δ3)*(1/np.cos(δ2))+l*(1/np.cos(δ2))*np.sin(δ3)


    b1 = -j*l*(1/np.sin(δ2+δ3))*np.tan(δ2)*np.tan(δ3)

    b2b1 = j*k*(1/np.cos(δ3)*np.tan(δ2))
    b2b2 = i*(1/np.cos(δ2))*np.tan(δ3)*(l+k*np.sin(δ2))
    b2mf = (np.cos(δ2+δ3)/np.sin(δ2+δ3))*(b2b1+b2b2) 

    b = b1 + b2mf
    cijkl = 1-b

    return [cijkl, -p1coeff, -p2coeff]  # cijkl - p1coeff*p1 - p2coeff*p2 >= 0 is the pycddlib format

def polyhedra_vcount_gen(ijklcomb):

    ineq_mat = []

    δ2,δ3 = valid_angle_pair_generator()

    for ijkl in ijklcomb:
        i,j,k,l = ijkl

        ineq_mat.append(inequality_gen(i,j,k,l,δ2,δ3))

    h_matrix = cdd.gmp.matrix_from_array(vectorized_fraction(ineq_mat),rep_type=cdd.RepType.INEQUALITY)
    poly = cdd.gmp.polyhedron_from_matrix(h_matrix)
    ext = cdd.gmp.copy_generators(poly)

    return [δ2,δ3,len(ext.array),ext.array]

def translation_to_mathematica_array(array):
    mathematica_array = ["{" + ", " .join(f"{frac.numerator}/{frac.denominator}" for frac in inside_array) + "}" for inside_array in array]

    return "{" + ", ".join(mathematica_array) + "}"

ijklcomb = np.array(list(itertools.product((-1,1),repeat=4)))

data = []

print("!"*100)
print("Generating Extremal correlations and the dual polytope, May take a lot of time")
for i in range(10000):
    if (i+1)%1000==0:
        print(i+1, " runs completed")
    data.append(polyhedra_vcount_gen(ijklcomb))
print("!"*100)
print("!"*100)
print("!"*100)
print("!"*100)
print("Data generation complete")

column_label = ["δ2","δ3","Vertex Count","vertices"]
df = pd.DataFrame(data,columns=column_label)
df['vertices']=df['vertices'].apply(lambda x: [inside_array[1:] for inside_array in x])
vertex_count = df["Vertex Count"].to_numpy()
quad = np.count_nonzero(vertex_count==4)
hexa = np.count_nonzero(vertex_count==6)
octa = np.count_nonzero(vertex_count==8)

vc = df["Vertex Count"]
print("unique vertex counts " , vc.unique())

x1=quad/(quad+hexa+octa)
x2=hexa/(quad+hexa+octa)
x3=octa/(quad+hexa+octa)

print("Fraction of total vertices\n")
print(f"Quadrilaterals: {x1}, Hexagons: {x2} and Octagons: {x3}")
print("\n")
print("Bad Vertices, Originate due to sampling too close to local/noexposed points")
print(f"Number of duals which are linesegments: {(vc==2).sum()} and the total number of single point duals are: {(vc==1).sum()}")

df1 = df.drop(df[df["Vertex Count"]==2].index)
df2 = df1.drop(df1[df1["Vertex Count"]==1].index)

custom_palette = {
    4: "#03051a",  
    6: "#cb1b4f",
    8: "#3CB371"
}
ax = sns.scatterplot(
    data=df2,
    x="δ2",
    y="δ3",
    hue="Vertex Count",
    s=3,
    palette=custom_palette,
    rasterized=True,
)


ax.set(xlabel=r"$\delta_2$", ylabel=r"$\delta_3$")

title = ax.get_legend().get_title().get_text()
ax.legend(markerscale=4, title=title)
print("Almost Done, saving and showing the image")
plt.savefig("vertex_count.png",format="png",dpi=600, bbox_inches="tight")
#plt.show()

df2.to_csv("δ2_δ3_and_vertex_count1e6.csv")

df3 = df2.loc[:,['δ2','δ3','vertices']]

df3['vertices'] = df3["vertices"].apply(translation_to_mathematica_array)
df3.to_csv("1e6data.csv",index=False)

for i, chunk in enumerate(pd.read_csv("1e6data.csv",chunksize=100)):
    output_file=f'data{i+1}.csv'
    chunk.to_csv(output_file,index=False)
    if (i+1)%10==0:
        print(f"{i+1} chunked file created")