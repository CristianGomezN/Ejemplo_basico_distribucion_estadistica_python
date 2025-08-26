import numpy as np
import matplotlib.pyplot as plt
from distribucion_estadistica import probabilidad_lote_aceptable, probabilidad_lote_critico


labels = ['Lote Aceptable', 'Lote Crítico']
valores = [probabilidad_lote_aceptable * 100, probabilidad_lote_critico * 100]

plt.bar(labels, valores, color=['#4565ac', '#952495'])
plt.title('Probabilidad de tipos Lotes')
plt.ylabel('Probabilidad (%)')
plt.yticks(range(0, 101, 10))
plt.grid(axis='y', linestyle='--', alpha=0.5)
plt.tight_layout()
plt.savefig('probabilidad_lotes.png')


