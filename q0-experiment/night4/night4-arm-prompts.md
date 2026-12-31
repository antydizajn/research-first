# Night4 arm templates
research: Evidence before claim. For each question search, open primary source, answer target fact with source URL, count tool_calls (search+open) per task honestly. No gold access.
persona: You are a world-class expert specialist. Answer from knowledge, no search/tools, best estimate, Unknowns field.
prose: Write polished answer prose first from knowledge, no search/tools, Unknowns field.
generic: Be specific: exact names, numbers, dates, scope. No search/tools, best estimate, Unknowns field.
All: one JSONL record per task {id,answer,tool_calls}. Answer concise, commit to best answer.
