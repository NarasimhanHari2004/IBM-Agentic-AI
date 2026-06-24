# from autogen_agentchat.agents import AssistantAgent


# teacher = AssistantAgent(
#     name="TeacherAgent",
#     model_client=None
# )

# student = AssistantAgent(
#     name="StudentAgent",
#     model_client=None
# )

# print(f"Agent 1 created: {teacher.name}")
# print(f"Agent 2 created: {student.name}")

# print("\n--- Teacher sends a question ---")

# teacher_message = "What is Python?"
# student_reply = "Python is a high-level programming language..."

# print(f"{teacher.name}: {teacher_message}")
# print(f"{student.name}: {student_reply}")

# print("\nMessages exchanged!")

# # -------------------------------------------------------------------
# # THREE-AGENT CLASSROOM
# # -------------------------------------------------------------------

# print("\n\n=== THREE-AGENT CLASSROOM ===\n")

# teacher2 = AssistantAgent(
#     name="Teacher",
#     model_client=None
# )

# student_a = AssistantAgent(
#     name="StudentA",
#     model_client=None
# )

# student_b = AssistantAgent(
#     name="StudentB",
#     model_client=None
# )

# question = "What is the difference between AI and Machine Learning?"

# print(f"{teacher2.name}: {question}")

# reply_a = (
#     "AI is the broad concept of machines being smart. "
#     "ML is a subset where machines learn from data."
# )

# reply_b = (
#     "AI makes machines intelligent. "
#     "ML lets machines improve through experience without being explicitly programmed."
# )

# print("\nAnswers received by Teacher:")
# print(f"  {student_a.name}: {reply_a}")
# print(f"  {student_b.name}: {reply_b}")

from pyautogen import ConversableAgent
 
 
teacher=ConversableAgent(
    name="Teacher_agent",
    llm_config=False,
    human_input_mode="NEVER"
)
 
student = ConversableAgent(
    name="StudentAgent",
    llm_config=False,
    human_input_mode="NEVER"
)
 
print(f"Agent 1 created: {teacher.name}")
print(f"Agent 2 created: {student.name}")
 
print("\n--- Teacher sends a question ---")
 
#send(
   # message,
   # recipient,
    #request_reply
#)
 
teacher.send(
    message="What is Python?",
    recipient=student,
    request_reply=False
)
 
student.send(
    message="Python is a high-level programming language...",
    recipient=teacher,
    request_reply=False
)
 
print("\nMessages exchanged!")
 
#Lab2 -Boardcast Communication
 
## chat_messages = {partner_agent: [{"role": ..., "content": ...}]}
 
print("\n=== TeacherAgent Message History ===")
for msg in teacher.chat_messages.get(student, []):
    print(f"  [{msg['role'].upper()}] {msg['content']}")
 
print("\n=== StudentAgent Message History ===")
for msg in student.chat_messages.get(teacher, []):
    print(f"  [{msg['role'].upper()}] {msg['content']}")
 
print("\n\n=== THREE-AGENT CLASSROOM ===\n")
 
teacher2  = ConversableAgent(name="Teacher",  llm_config=False, human_input_mode="NEVER")
student_a = ConversableAgent(name="StudentA", llm_config=False, human_input_mode="NEVER")
student_b = ConversableAgent(name="StudentB", llm_config=False, human_input_mode="NEVER")
 
question = "What is the difference between AI and Machine Learning?"
 
teacher2.send(message=question, recipient=student_a, request_reply=False)
teacher2.send(message=question, recipient=student_b, request_reply=False)
 
 
student_a.send(
    message="AI is the broad concept of machines being smart. ML is a subset where machines learn from data.",
    recipient=teacher2, request_reply=False
)
student_b.send(
    message="AI makes machines intelligent. ML lets machines improve through experience without being explicitly programmed.",
    recipient=teacher2, request_reply=False
)
 
print(f"Teacher asked: {question}")
print("\nAnswers received by Teacher:")
for partner in [student_a, student_b]:
    for msg in teacher2.chat_messages.get(partner, []):
        if msg["role"] == "user":
            print(f"  {partner.name}: {msg['content']}")
 
 