from agents.agent import Agent
from scenarios.negotiation import NegotiationSimulation

landowner = Agent(
    name="Forest Landowner",
    persona="You own private forest land and are worried about losing income if a new nature reserve boundary cuts into your logging area."
)

conservationist = Agent(
    name="Conservation Officer",
    persona="You represent a conservation agency and want to expand the nature reserve to protect an endangered species' habitat. You have some flexibility on boundaries but not on the core protected area."
)

sim = NegotiationSimulation(
    agent_a=landowner,
    agent_b=conservationist,
    opening_message="We propose expanding the reserve boundary by 200 hectares into the northern forest plot.",
    rounds=3,
)

transcript = sim.run()

for entry in transcript:
    print(f"[Round {entry['round']}] {entry['sender']}: {entry['content']}\n")

filepath = sim.save()
print(f"Transcript saved to: {filepath}")
print("Final reputations:", sim.final_reputations())