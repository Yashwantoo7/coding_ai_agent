from agents.planner import generate_plan
from agents.coder import generate_code
from tools.file_tools import write_file

task = "Build a REST API in Flask for a todo app"

plan = generate_plan(task)

first_step = plan[0]
print("Executing Step:", first_step)

files = generate_code(first_step)

for file in files:
    write_file(file["filename"], file["content"])
