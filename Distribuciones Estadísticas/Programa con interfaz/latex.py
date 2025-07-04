
import matplotlib.pyplot as plt
import matplotlib.patheffects as path_effects

fig = plt.figure(figsize=(5, 1.5))
text = fig.text(0.5, 0.5, 'Hello path effects world!\nThis is the normal '
                          'path effect.\nPretty dull, huh?'
                'unicode math: $λ=∑_i^∞ μ_i^2$',
                ha='center', va='center', size=10)
text.set_path_effects([path_effects.Normal()])
plt.show()

import matplotlib.pyplot as plt
import matplotlib as mpl

mpl.rcParams['font.size'] = 20
mpl.rcParams['text.usetex'] = True
mpl.rcParams['text.latex.preamble'] = r'\usepackage{{amsmath}}'

fig, ax = plt.subplots()

ax.text(0.6, 0.6, r'$\begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}$')

plt.show()
