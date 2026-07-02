import ollama


FLEXIBLE_WORDS = ["compromise", "flexible", "understand", "willing", "explore", "alternative"]
RIGID_WORDS = ["must", "cannot", "core", "non-negotiable", "reiterate", "insist"]


class Agent:
    """
    An LLM-backed agent that participates in a negotiation.
    Holds a persona, a short-term memory of recent messages,
    a long-term summary of the negotiation so far, and a
    stance score that shifts based on the tone of its own replies.
    """

    def __init__(self, name, persona, model="llama3.2:3b", stance=0.5):
        self.name = name
        self.persona = persona
        self.model = model
        self.short_term_memory = []
        self.long_term_summary = ""
        self.stance = stance          # 0 = rigid, 1 = flexible
        self.reputation = {}          # other agent name -> score (0-1)

    def _build_prompt(self, latest_message):
        recent = "\n".join(
            f"{m['sender']}: {m['content']}" for m in self.short_term_memory[-5:]
        )

        prompt = f"""You are {self.name}, a stakeholder in a negotiation.
Your persona: {self.persona}
Your current stance: {"flexible and open to compromise" if self.stance > 0.6 else "firm and cautious" if self.stance < 0.4 else "moderate"}

Summary of negotiation so far: {self.long_term_summary or "This is the start of the negotiation."}

Recent messages:
{recent or "None yet."}

Latest message to respond to:
{latest_message}

Respond in character, in 2-3 sentences, staying true to your persona's interests and current stance."""
        return prompt

    def _update_stance(self, text):
        """
        Nudges stance up or down based on keyword tone of the agent's own reply.
        Deterministic and cheap — no extra LLM call needed.
        """
        text_lower = text.lower()
        flexible_hits = sum(text_lower.count(w) for w in FLEXIBLE_WORDS)
        rigid_hits = sum(text_lower.count(w) for w in RIGID_WORDS)

        delta = (flexible_hits - rigid_hits) * 0.05
        self.stance = max(0.0, min(1.0, self.stance + delta))

    def update_reputation(self, other_name, other_stance):
        """
        Tracks how flexible/rigid the other agent has been perceived to be.
        """
        self.reputation[other_name] = other_stance

    def respond(self, latest_message):
        prompt = self._build_prompt(latest_message)

        response = ollama.chat(
            model=self.model,
            messages=[{"role": "user", "content": prompt}],
        )

        reply = response["message"]["content"].strip()

        self.short_term_memory.append({"sender": "other", "content": latest_message})
        self.short_term_memory.append({"sender": self.name, "content": reply})

        self._update_stance(reply)

        return reply