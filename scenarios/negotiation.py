import json
import os
from datetime import datetime


class NegotiationSimulation:
    """
    Runs a structured multi-round negotiation between two agents,
    logging every message plus each agent's stance as JSON.
    """

    def __init__(self, agent_a, agent_b, opening_message, rounds=3, log_dir="logs"):
        self.agent_a = agent_a
        self.agent_b = agent_b
        self.opening_message = opening_message
        self.rounds = rounds
        self.log_dir = log_dir
        self.transcript = []

    def run(self):
        message = self.opening_message
        self._log_message(sender="system", content=message)

        for round_num in range(1, self.rounds + 1):
            reply_a = self.agent_a.respond(message)
            self._log_message(
                sender=self.agent_a.name,
                content=reply_a,
                round_num=round_num,
                stance=self.agent_a.stance,
            )

            reply_b = self.agent_b.respond(reply_a)
            self._log_message(
                sender=self.agent_b.name,
                content=reply_b,
                round_num=round_num,
                stance=self.agent_b.stance,
            )

            # each agent tracks how flexible the other appears
            self.agent_a.update_reputation(self.agent_b.name, self.agent_b.stance)
            self.agent_b.update_reputation(self.agent_a.name, self.agent_a.stance)

            message = reply_b

        return self.transcript

    def _log_message(self, sender, content, round_num=0, stance=None):
        entry = {
            "round": round_num,
            "sender": sender,
            "content": content,
            "stance": round(stance, 3) if stance is not None else None,
        }
        self.transcript.append(entry)

    def final_reputations(self):
        return {
            self.agent_a.name: self.agent_a.reputation,
            self.agent_b.name: self.agent_b.reputation,
        }

    def save(self, filename=None):
        os.makedirs(self.log_dir, exist_ok=True)
        if filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"negotiation_{timestamp}.json"

        filepath = os.path.join(self.log_dir, filename)

        output = {
            "transcript": self.transcript,
            "final_reputations": self.final_reputations(),
        }

        with open(filepath, "w") as f:
            json.dump(output, f, indent=2)

        return filepath