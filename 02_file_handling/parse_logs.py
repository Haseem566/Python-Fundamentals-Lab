# Wrap code in a function for clean, reusable structure
def main():
    try:
        # Open the server log file in read mode
        with open('server_log', 'r') as f:
            for x in f:
                # Remove extra spaces and newlines
                c_line = x.strip()

                # Check if the line starts with CRITICAL or WARNING
                if c_line.startswith(('CRITICAL', 'WARNING')):
                    print(f'Alert : {c_line}')

    # Catch error if server_log file is missing
    except FileNotFoundError:
        print('File not found')


# Standard entry point to execute main() when script runs
if __name__ == '__main__':
    main()