from autogen_agentchat.teams import RoundRobinGroupChat
from autogen_agentchat.conditions import TextMentionTermination
from src.agents import get_reporter_agent, get_editor_agent

def build_news_team() -> RoundRobinGroupChat:
    reporter = get_reporter_agent()
    editor = get_editor_agent()

    # Pattern: RoundRobinGroupChat (PDF Page 6)
    # This creates a predictable loop: Reporter -> Editor -> Reporter...
    # We use a Termination Condition to break the loop when the Editor finishes.
    
    termination = TextMentionTermination("TERMINATE")

    team = RoundRobinGroupChat(
        participants=[reporter, editor],
        termination_condition=termination
    )
    
    return team