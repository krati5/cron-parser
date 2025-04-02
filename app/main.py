import argparse
import sys
from utils.cron_parser import CronParser

CRON_EXP_LEN = 6

def main(cron_expression):

    try:
        cron_parser_obj = CronParser(cron_expression, CRON_EXP_LEN)
        cron_parser_obj.parse_cron()
        output = cron_parser_obj.get_output()

        for line in output:
            print(line)
    except Exception as error:
        print(error)
        sys.exit(1)


if __name__ == '__main__':
        
    # Create a parser object
    parser = argparse.ArgumentParser(description="parses a cron string and expands each fieldto show the times at which it will run")

    # Add argument cron_expression to input the cron string from command line
    parser.add_argument("cron_expression", type = str, help = "a cron string")

    # parse arguments from command line
    args = parser.parse_args()

    main(args.cron_expression)

