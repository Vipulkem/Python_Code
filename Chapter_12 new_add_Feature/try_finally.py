
# try:
#     a = int(input("Enter the number : "))

# except Exception as e:
#     print(e)

# finally:  # Always run
#     print("Hey, i am in ifinally block")

def main():
    try:
        a = int(input("Enter the number : "))

    except Exception as e:
        print(e)

    finally:  # Always run
        print("Hey, i am in ifinally block")

main()