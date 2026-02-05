import argparse 



# # 0

# parser = argparse.ArgumentParser()
# parser.add_argument("--name")
# parser.add_argument('--age')

# args = parser.parse_args()
# print(f"args --> {args} and type of args is {type(args)}")
# print(args.name, args.age)
#===============================================================================#

# # 1
# Types: int, str (default), float, bool

# parser = argparse.ArgumentParser()
# parser.add_argument("--name", type=str)
# parser.add_argument('--age', type=int)

# args = parser.parse_args()

# print(f"args --> {args}")
#===============================================================================#

# # 2
# Required option

# parser = argparse.ArgumentParser()
# parser.add_argument("--name", type=str, required=True)
# parser.add_argument('--age', type=int, required=True)

# args = parser.parse_args()
# print(f"args --> {args}")
#===============================================================================#


# # 3 
# # Short flags
# parser = argparse.ArgumentParser()
# parser.add_argument("--name", "--nm", type=str, required=True)
# args = parser.parse_args()
# print(f"args --> {args}")

# # python3 cli.py --nm emon & python3 cli.py --name emon >> both works and store value to the first argument (name)
#===============================================================================#

# # 4 
# # Default value 
# parser = argparse.ArgumentParser()
# parser.add_argument("--name", default="gleen")
# print(parser.parse_args())
#===============================================================================#

# # 5 
# # Help descriptions (Best practice use help always)

# parser = argparse.ArgumentParser()

# parser.add_argument("--name", type=str, required=True, help="name of the user")
# print(parser.parse_args())
#===============================================================================#

# # 6 
# # Choices (limit valid values)

# parser = argparse.ArgumentParser()
# parser.add_argument('--currency', choices=["BDT", "USD", "EUR"], default="BDT")
# print(parser.parse_args())
#===============================================================================#


# 7 
# Subcommands (REAL CLI LEVEL)
# Examples: git add, git commit,...


parser = argparse.ArgumentParser()
subparser = parser.add_subparsers(dest="command")

# Add parser
add_parser = subparser.add_parser("add")
add_parser.add_argument("--amount", type=int, default=0)

# List parser
list_parser = subparser.add_parser("list")

# All arguments 
args = parser.parse_args()
#print(f"args --> {args}")

if args.command == "add":
    print("Adding amount:", args.amount)

elif args.command == "list":
    print("Listing items...")


# Here dest="command" Store the subcommand name (add, list, etc.) inside args.command. "command" it can be any name”












