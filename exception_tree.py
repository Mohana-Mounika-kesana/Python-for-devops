import inspect
import builtins


def show_tree(base, level=0, max_depth=2):

    if level > max_depth:
        return

    for name, obj in vars(builtins).items():

        if (
            inspect.isclass(obj)
            and base in obj.__bases__
        ):

            print("    " * level + f"- {name}")

            show_tree(obj, level + 1, max_depth)


print("Python Built-in Exception Hierarchy")
print("-----------------------------------")
print("Exception")

show_tree(Exception, max_depth=2)
