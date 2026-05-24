def print_stack(stack):
    return "[" + ", ".join(stack) + "]"


def simulate_pda(input_string):

    stack = ["$"]
    i = 0

    print("\n----------------")
    print(f"Input: {input_string}")
    print(f"Initial Stack: {print_stack(stack)}\n")

    while i < len(input_string):

        if input_string[i] == "\\":

            if i + 1 < len(input_string):

                escaped = input_string[i:i+2]

                if escaped == "\\<" or escaped == "\\>":

                    print(f"Read escaped symbol: {escaped}")
                    print("No stack change")
                    print(f"Stack: {print_stack(stack)}\n")

                    i += 2
                    continue

        if input_string[i] == "<" and i + 1 < len(input_string):

            if input_string[i + 1] == "/":

                end = input_string.find(">", i)

                if end == -1:
                    print("Invalid closing tag.")
                    print("Result: REJECT")
                    return

                tag = input_string[i + 2:end]

                print(f"Read closing tag: </{tag}>")

                if len(stack) > 1 and stack[-1] == tag:

                    stack.pop()

                    print(f"Pop '{tag}'")
                    print(f"Stack: {print_stack(stack)}\n")

                else:

                    expected = stack[-1] if len(stack) > 1 else "$"

                    print(f"Expected top: {tag}")
                    print(f"Actual top: {expected}")
                    print("No valid transition.")
                    print("Result: REJECT")
                    return

                i = end + 1
                continue

            else:

                end = input_string.find(">", i)

                if end == -1:
                    print("Invalid opening tag.")
                    print("Result: REJECT")
                    return

                tag = input_string[i + 1:end]

                if not tag.islower():

                    print(f"Invalid tag name: {tag}")
                    print("Only lowercase tags allowed.")
                    print("Result: REJECT")
                    return

                print(f"Read opening tag: <{tag}>")

                stack.append(tag)

                print(f"Push '{tag}'")
                print(f"Stack: {print_stack(stack)}\n")

                i = end + 1
                continue

        i += 1

    print("--------------")

    if stack == ["$"]:

        print(f"Final Stack: {print_stack(stack)}")
        print("Result: ACCEPT")

    else:

        print(f"Final Stack: {print_stack(stack)}")
        print("Unmatched opening tags remain.")
        print("Result: REJECT")


def main():

    user_input = input("Enter input string: ")
    simulate_pda(user_input)


if __name__ == "__main__":
    main()