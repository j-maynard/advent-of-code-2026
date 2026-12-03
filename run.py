#!/usr/bin/env python3
import getopt
from posixpath import isfile
from sys import argv, exit, path
from pathlib import Path
path.append('src')
from day01 import day1
from day02 import day2
from day03 import day3

dayFunctions = {1: day1, 2: day2, 3: day3}
MIN_DAYS = min(dayFunctions.keys())
MAX_DAYS = max(dayFunctions.keys())

def main():
    day = None
    input = None
    argvList = argv[1:]
    try:
        opts, _ = getopt.getopt(argvList, "d:i:", ["day=", "input="])
    except:
        print("Error passing command line arguments")
        exit(2)

    for opt, arg in opts:
        if opt in ('-d', '--day'):
            day = arg
        elif opt in ('-i', '--input'):
            input = arg

    if input is None:
        print('You must specify an input file')
        exit(1)

    if day is None:
        print('You must specify a day to run')
        exit(1)

    try:
        if int(day) < MIN_DAYS or int(day) > MAX_DAYS:
            raise('BAD DAY')
    except:
        print(f'Day must be a number between {MIN_DAYS} and {MAX_DAYS}')
        exit(1)

    file = Path(input)
    if not file.is_file():
        print(f'Unable to access file: {input}')
        exit(1)

    print(dayFunctions[int(day)](input))

if __name__ == "__main__":
    main()
