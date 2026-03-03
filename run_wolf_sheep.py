"""Run the Mesa Wolf-Sheep predation model (batch, no GUI)."""
from mesa.examples.advanced.wolf_sheep.agents import Sheep, Wolf
from mesa.examples.advanced.wolf_sheep.model import WolfSheep

model = WolfSheep(width=20, height=20, initial_sheep=100, initial_wolves=50, grass=True)

max_steps = 100
for step in range(max_steps):
    model.step()
    wolves = len(model.agents_by_type[Wolf])
    sheep = len(model.agents_by_type[Sheep])
    if step % 20 == 0 or step == max_steps - 1:
        print(f"  Step {step:3d}: Wolves={wolves}, Sheep={sheep}")
    if wolves == 0 or sheep == 0:
        print(f"Wolf-Sheep: One population extinct at step {step + 1}.")
        break
else:
    print(f"Wolf-Sheep: Ran {max_steps} steps.")

df = model.datacollector.get_model_vars_dataframe()
print(f"  Final: Wolves={df['Wolves'].iloc[-1]}, Sheep={df['Sheep'].iloc[-1]}")
