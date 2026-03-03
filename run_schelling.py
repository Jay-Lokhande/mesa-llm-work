"""Run the Mesa Schelling segregation model (batch, no GUI)."""
from mesa.examples.basic.schelling.model import Schelling

# 20x20 grid, 80% density, 50% minority, homophily=0.4 (need ~3 similar of 8 neighbors)
model = Schelling(height=20, width=20, density=0.8, minority_pc=0.5, homophily=0.4)

max_steps = 100
for step in range(max_steps):
    model.step()
    if not model.running:
        print(f"Schelling: All agents happy after {step + 1} steps.")
        break
else:
    print(f"Schelling: Stopped after {max_steps} steps (some agents still unhappy).")

df = model.datacollector.get_model_vars_dataframe()
print(f"  Final: happy={model.happy}, population={len(model.agents)}, pct_happy={df['pct_happy'].iloc[-1]:.1f}%")
