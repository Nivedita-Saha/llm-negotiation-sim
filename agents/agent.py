import ollama


class Agent:
    """
    An LLM-backed agent that participates in a negotiation.
    Holds a persona, a short-term memory of recent messages,
    and a long-term summary of the negotiation so far.
    """

    def __init__(self, name, persona, model="llama3.2:3b"):
        self.name = name
        self.persona = persona
        self.model = model
        self.short_term_memory = []   # list of recent message dicts
        self.long_term_summary = ""   # running summary, updated periodically

    def _build_prompt(self, latest_message):
        """
        Combines persona + long-term summary + recent messages
        into a single prompt for the LLM.
        """
        recent = "\n".join(
            f"{m['sender']}: {m['content']}" for m in self.short_term_memory[-5:]
        )

        prompt = f"""You are {self.name}, a stakeholder in a negotiation.
Your persona: {self.persona}

Summary of negotiation so far: {self.long_term_summary or "This is the start of the negotiation."}

Recent messages:
{recent or "None yet."}

Latest message to respond to:
{latest_message}

Respond in character, in 2-3 sentences, staying true to your persona's interests."""
        return prompt

    def respond(self, latest_message):
        """
        Generates a response from this agent using the local LLM.
        """
        prompt = self._build_prompt(latest_message)

        response = ollama.chat(
            model=self.model,
            messages=[{"role": "user", "content": prompt}],
        )

        reply = response["message"]["content"].strip()

        # update memory
        self.short_term_memory.append({"sender": "other", "content": latest_message})
        self.short_term_memory.append({"sender": self.name, "content": reply})

        return reply