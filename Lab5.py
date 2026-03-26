tasks = {}

num_tasks = int(input("Enter number of tasks: "))

for _ in range(num_tasks):
    name = input("Enter task name: ")
    num_deps = int(input(f"How many dependencies for {name}? "))

    dependencies = []
    for i in range(num_deps):
        dep_name = input(f"Enter dependency {i + 1}: ")
        dependencies.append(dep_name)

    tasks[name] = dependencies


print("\nTASK STRUCTURE:")
for task, deps in tasks.items():
    print(f"{task} -> {deps}")


print("\nINITIAL TASKS (no dependencies):")
initial_tasks = [t for t, d in tasks.items() if len(d) == 0]
if not initial_tasks:
    print("None")
else:
    for t in initial_tasks:
        print(t)


execution_order = []
completed_tasks = set()
remaining_tasks = list(tasks.keys())

print("\nEXECUTION ORDER:")


progress_made = True
while remaining_tasks and progress_made:
    progress_made = False

    for task in remaining_tasks[:]:
        dependencies = tasks[task]
        if all(dep in completed_tasks for dep in dependencies):
            execution_order.append(task)
            completed_tasks.add(task)
            remaining_tasks.remove(task)
            print(f"Step {len(execution_order)}: {task}")
            progress_made = True


if not remaining_tasks:
    print("ALL TASKS COMPLETED SUCCESSFULLY")
else:

    print("No task can be started.")
    print("ERROR: Circular dependency detected!")
    print("These tasks could not be completed:")
    for task in remaining_tasks:
        print(task)