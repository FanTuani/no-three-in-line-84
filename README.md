# A 157-point no-three-in-line configuration on the 84 × 84 grid

The file [points.txt](points.txt) lists 157 distinct points in
$\{0,\ldots,83\}^2$ with no three on a common straight line. This gives
$D(84)\ge 157$, where $D(n)$ is the maximum size of such a set on the
$n\times n$ grid. Whether 157 improves the previous best known lower bound
has yet to be confirmed.

## Verify the coordinates

From the repository directory, run the following command with Python 3.
It uses only the standard library.

```sh
python3 verify.py
```

Each line of the coordinate file gives one space-separated pair `x y`.
The verifier checks the grid bounds, counts distinct points and tests all
632,710 unordered triples using exact integer arithmetic. Three points
$A,B,C$ are collinear precisely when
$(B_x-A_x)(C_y-A_y)=(B_y-A_y)(C_x-A_x)$.

The verifier also reconstructs the set from its starting configuration.
A successful run prints both lines below.

```text
Verified 157 distinct points in the grid and 632,710 noncollinear triples.
Reconstruction from the published 76 by 76 configuration agrees exactly.
```

## Reconstruct the configuration

Start with the 152-point configuration encoded in [seed76.txt](seed76.txt).
It was the second of the two order-76 entries in the copy of Achim
Flammenkamp's catalogue used for this search. The first character labels
the symmetry class. Each subsequent pair encodes the two occupied
columns of one row, starting with row zero. The decoding alphabet is in
[verify.py](verify.py).

1. Translate every point by $(2,2)$.
2. Remove the four points `(3,53) (31,62) (53,76) (62,48)`.
3. Insert the nine points `(0,1) (0,62) (1,79) (31,81) (62,79)
   (78,0) (81,48) (81,83) (83,81)`.

The resulting set has $152-4+9=157$ points.

## Sources and computational provenance

Achim Flammenkamp maintains the source catalogue and credits Marijn Heule
with the order-76 milestone. [Order-76 history](https://wwwhomes.uni-bielefeld.de/achim/no3in/readme.html#A)
 · [Catalogue of encoded configurations](https://wwwhomes.uni-bielefeld.de/achim/no3in/download/all_known_solutions)

FanTuani initiated the investigation. OpenAI Codex carried out the
computational search, implemented the verifier and prepared this description.
