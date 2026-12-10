import argparse

#Step 1 : Main parser
parser = argparse.ArgumentParser(
    description="Code Snippet Manager"
)

#Step 2 : Create subprasers
subparsers = parser.add_subparsers(
    dest = "command",
    required=True
)

#Step 3 : Create add subpraser
add_parser = subparsers.add_parser("add")
list_parser = subparsers.add_parser("list")
view_parser = subparsers.add_parser("view")
search_parser = subparsers.add_parser("search")
update_parser = subparsers.add_parser("update")
delete_parser = subparsers.add_parser("delete")

#Step 4 : Add arguments
add_parser.add_argument("--title",required=True)
add_parser.add_argument("--code",required=True)
add_parser.add_argument("--language",required=True)
add_parser.add_argument("--tags",required=True)

view_parser.add_argument("--id",required=True,type=int)

search_parser.add_argument("--keyword",required=True)

update_parser.add_argument("--id",required=True,type=int)
update_parser.add_argument("--title",required=True)
update_parser.add_argument("--code",required=True)
update_parser.add_argument("--language",required=True)
update_parser.add_argument("--tags",required=True)

delete_parser.add_argument("--id",required=True,type=int)

#Step 5 : Parse the arguments
args = parser.parse_args()

if args.command == "add" :
    print(args.title)
    print(args.code)
    print(args.language)
    print(args.tags)

elif args.command == "view" : 
    print(args.id)

elif args.command == "search" :
    print(args.keyword)

elif args.command == "update" :
    print(args.id)

elif args.command == "delete" :
    print(args.id)