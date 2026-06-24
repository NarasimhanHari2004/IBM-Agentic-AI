from typing import TypedDict

from langgraph.graph import END, StateGraph

# Create the State
class StudentState(TypedDict):
    name: str
    marks: int
    grade: str
    feedback: str
    status: str

# Create Node-1
def calculate_grade(state):
    marks = state['marks']

    if marks >= 90:
        grade = 'A'
    elif marks >= 75:
        grade = 'B'
    else:
        grade = 'C'

    return {
        'grade': grade
    }

# Create Node-2
def generate_feedback(state):
    grade = state['grade']

    feedback_map = {
        'A': 'Excellent work!',
        'B': 'Good job, but there is room for improvement.',
        'C': 'Needs improvement. Consider reviewing the material.'
    }

    return {
        'feedback': feedback_map[grade]
    }

# Create Node-3
def update_status(state):
    marks = state['marks']

    if marks >= 60:
        status = "Pass"
    else:
        status = "Fail"

    return {
        'status': status
    }

# Create Workflow
builder = StateGraph(StudentState)

# Add Nodes
builder.add_node('calculate_grade', calculate_grade)
builder.add_node('generate_feedback', generate_feedback)
builder.add_node('update_status', update_status)

# Set Entry Point
builder.set_entry_point('calculate_grade')

# Connect Nodes
builder.add_edge('calculate_grade', 'generate_feedback')
builder.add_edge('generate_feedback', 'update_status')
builder.add_edge('update_status', END)

# Compile Workflow
graph = builder.compile()

# Invoke
result = graph.invoke({
    'name': 'Ram',
    'marks': 89
})

print(result)