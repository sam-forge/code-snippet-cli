from database import Database
from cli import create_parser

def main():
    
    # Step 1 : Create the parser and parse the arguments
    parser = create_parser()
    args = parser.parse_args()
    
    # Step 2 : Create database object and connect to the database
    db = Database()
    db.connect_db()
    
    # Step 3 : Execute the selected command
    if args.command == "add" :
        db.add_snippet(
            args.title,
            args.code,
            args.language,
            args.tags
        )
        print("Snippet added successfully!")
        
    elif args.command == "list" :
        snippets = db.get_all_snippets()
        for snippet in snippets:
            print(snippet)
            
    elif args.command == "view" :
        snippet = db.get_snippet_by_id(args.id)
        if snippet :
            print(snippet)
        else:
            print("Snippet not found!")
        
    elif args.command == "search" :
        result = db.search_snippets(args.keyword)
        if result :
            for snippet in result:
                print(snippet)
        else:
            print("No matching snippets found!")
            
    elif args.command == "update" :
        result = db.update_snippet(
            args.id,
            args.title,
            args.code,
            args.language,
            args.tags
        )
        if result :
            print("Snippet updated successfully!")
        else:
            print("Snippet not found!")
            
    elif args.command == "delete" :
        result = db.delete_snippet(args.id)
        if result :
            print("Snippet deleted successfully!")
        else:
            print("Snippet not found!")

    #Step 4 : Close the database connection
    db.conn.close()

if __name__ == "__main__":
    main()