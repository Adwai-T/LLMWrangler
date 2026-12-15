from wrangler.cli import main

# Ensures that the enclosed code executes when the module is 
# used as an entry point rather than when it is imported normally.
if __name__ == "__main__":
    raise SystemExit(main())
# SystemExit passes our main() function's return value back to the
# operating system as the program's exit code

