"""
llm_planner.py — turn a text command into ONE validated action name.

Pipeline:
  1. Try the LLM (if enabled) -> must return JSON {"action": ..., "reason": ...}
  2. VALIDATE: action must be in the allowed set, else rejected
  3. If the LLM is off, fails, times out, or returns junk -> keyword fallback

This validation layer is a core part of the original design: the LLM suggests,
the controller decides.
"""
import json
import re
import config

MAX_ACTIONS = 3   # longest combo the LLM may request

# Keyword fallback — works with no internet. Order matters (first match wins).
KEYWORDS = [
    (("forward", "come", "go ahead", "walk"), "walk_forward"),
    (("back", "reverse", "backward"),          "walk_backward"),
    (("left",),                                 "turn_left"),
    (("right",),                                "turn_right"),
    (("sit",),                                  "sit"),
    (("stand", "get up", "up"),                 "stand"),
    (("lie", "lay", "down", "sleep"),           "lie_down"),
    (("wag", "happy", "good dog", "good boy", "good girl"), "wag_tail"),
    (("bark", "speak", "talk"),                 "bark"),
]

SYSTEM_PROMPT = """You are the decision module for a small quadruped robot dog.
Choose 1 to {max_actions} actions, in order, from this list to carry out the user's command:

{actions}

Current sensor state:
{sensors}

Rules:
- Pick the closest matching action even if the wording differs (for example "spin left" or "rotate left" means turn_left, "come here" means walk_forward, "give me your paw" means shake_hands).
- If the user asks for several things ("bark and shake your head"), list them in order. Actions run one after another.
- If an obstacle is blocking forward motion, never choose walk_forward.
- Choose ["none"] only if no action reasonably matches, or the request is unsafe or impossible.
- Reply ONLY with JSON: {{"actions": ["<action_name>", ...], "reason": "<short reason>"}}"""


class Planner:
    def __init__(self, allowed_actions, action_descriptions):
        self.allowed = allowed_actions
        self.descriptions = action_descriptions
        self.client = None
        if config.USE_LLM:
            try:
                from openai import OpenAI
                self.client = OpenAI(timeout=config.LLM_TIMEOUT_SEC)
                print(f"[planner] LLM enabled ({config.LLM_MODEL})")
            except Exception as e:
                print(f"[planner] LLM unavailable, keyword mode only: {e}")

    # ---------------- public ----------------
    def plan(self, command, sensors):
        """Return (list_of_action_names, source, reason)."""
        if self.client:
            result = self._ask_llm(command, sensors)
            if result:
                return result
        action = self.keyword_match(command)
        return [action], "keyword", "matched keyword" if action != "none" else "no keyword matched"

    def keyword_match(self, command):
        for words, action in KEYWORDS:
            # whole-word match so 'backflip' does not trigger 'back'
            if any(re.search(rf"\b{re.escape(w)}\b", command) for w in words):
                return action
        return "none"

    # ---------------- LLM ----------------
    def _ask_llm(self, command, sensors):
        prompt = SYSTEM_PROMPT.format(max_actions=MAX_ACTIONS, actions=self.descriptions,
                                      sensors=json.dumps(sensors, indent=2))
        try:
            resp = self.client.chat.completions.create(
                model=config.LLM_MODEL,
                messages=[{"role": "system", "content": prompt},
                          {"role": "user", "content": command}],
                response_format={"type": "json_object"},
                temperature=0,
            )
            raw = resp.choices[0].message.content
        except Exception as e:
            print(f"[planner] LLM call failed -> keyword fallback ({e})")
            return None
        return self._validate(raw)

    def _validate(self, raw):
        """Reject anything that isn't valid JSON naming only allowed actions."""
        try:
            data = json.loads(raw)
            actions = data.get("actions", data.get("action"))
            if isinstance(actions, str):
                actions = [actions]
            actions = [str(a).strip() for a in actions]
            reason = str(data.get("reason", ""))[:120]
        except (json.JSONDecodeError, AttributeError, TypeError):
            print(f"[planner] REJECTED malformed LLM reply: {raw!r}")
            return None
        if not actions or len(actions) > MAX_ACTIONS:
            print(f"[planner] REJECTED: LLM asked for {len(actions)} actions (max {MAX_ACTIONS})")
            return None
        bad = [a for a in actions if a not in self.allowed]
        if bad:
            print(f"[planner] REJECTED unknown action(s) from LLM: {bad}")
            return None
        if len(actions) > 1:
            actions = [a for a in actions if a != "none"] or ["none"]
        return actions, "llm", reason
