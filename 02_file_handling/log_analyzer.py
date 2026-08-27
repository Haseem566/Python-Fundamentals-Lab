## Analyzes app.log, counts log severities, and exports summary report with error details

def log_analyzer():
    try:
        counts = {"ERROR": 0, "WARNING": 0, "INFO": 0, "CRITICAL": 0}
        errors = []

        with open('app.log', 'r') as file:
            for line in file:
                c_line = line.strip()
                parts = c_line.split(':', 1)

                tag = parts[0]
                msg = parts[1]
                if tag in counts:
                    counts[tag] += 1
                if tag == 'ERROR':
                    errors.append(msg)

        with open('Summary--of--logs.txt', 'w') as report:
            report.write('LOG SUMMARY REPORT\n')
            for key,value in counts.items():
                report.write(key + ':' + str(value) + '\n')
            report.write("\n-- ERROR DETAILS --\n")
            for error in errors:
                report.write(f"- {error}\n")


    except FileNotFoundError:
        print("File not found")

if __name__ == '__main__':
    log_analyzer()

