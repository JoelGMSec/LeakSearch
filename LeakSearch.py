#!/usr/bin/python3
#============================#
#  LeakSearch by @JoelGMSec  #
#    https://darkbyte.net    #
#============================#

import os
import json
import argparse
from tabulate import tabulate
from neotermcolor import colored

banner = r"""
  _               _     ____                      _     
 | |    ___  __ _| | __/ ___|  ___  __ _ _ __ ___| |__  
 | |   / _ \/ _` | |/ /\___ \ / _ \/ _` | '__/ __| '_ \ 
 | |__|  __/ (_| |   <  ___) |  __/ (_| | | | (__| | | |
 |_____\___|\__,_|_|\_\|____/ \___|\__,_|_|  \___|_| |_|"""

banner2 = r"""                                               
  ------------------- by @JoelGMSec -------------------
  """

def find_leaks_local_db(database, keyword, number):
    if not os.path.exists(database):
        raise FileNotFoundError(f"Local database file not found: {database}")

    if database.endswith('.json'):
        with open(database, 'r', encoding='utf-8') as json_file:
            data = json.load(json_file)
        if not isinstance(data, dict) or not isinstance(data.get("lines"), list):
            raise ValueError("JSON local database must contain a 'lines' array")
        lines = data["lines"]
        if not all(isinstance(line, str) for line in lines):
            raise ValueError("JSON local database lines must all be strings")
    else:
        with open(database, 'r', encoding='utf-8') as text_file:
            lines = text_file.readlines()

    if number is not None and number <= 0:
        return []

    results = []
    for line in lines:
        line = line.strip()
        if keyword.lower() in line.lower():
            results.append(line)
            if number is not None and len(results) >= number:
                break

    return results

def main(database, keyword, output=None, number=20):
    print(colored(f"[>] Searching for {keyword} in local file {database}..", "yellow"))
    results = find_leaks_local_db(database.strip(), keyword.strip(), number)

    if not results:
        print(colored(f"\n[!] No matches found in local file {database}!\n", "red"))
    else:
        print_results(results, output, number)

def print_results(results, output, number):
    print(colored(f"\n[-] Selecting the first {len(results)} results..", "blue"))
    headers = ["Username@Domain", "Password"]
    table_data = []

    for line in results:
        parts = line.split(":")
        if len(parts) == 2:
            username_domain, password = parts
            table_data.append([username_domain, password])

    if output is not None:
        if output.endswith('.json'):
            with open(output, 'w') as json_file:
                json.dump({"lines": results}, json_file, indent=2)
                print(colored(f"[+] Data saved successfully in {output}!\n", "green"))
        else:
            with open(output, 'w') as txt_file:
                txt_file.write(tabulate(table_data, headers, showindex="never"))
                print(colored(f"[+] Data saved successfully in {output}!\n", "green"))
    else:
        print(colored("[+] Done!\n", "green"))
        print(tabulate(table_data, headers, showindex="never"))
        print()

if __name__ == '__main__':
    print(colored(banner, "blue"))
    print(colored(banner2, "green"))
    parser = argparse.ArgumentParser()
    demo_database = os.path.join(os.path.dirname(os.path.abspath(__file__)), "demo_data.txt")
    parser.add_argument(
        "-d", "--database", default=demo_database,
        help="Local text or JSON file (defaults to the bundled synthetic demo data)",
    )
    parser.add_argument("-k", "--keyword", help="Keyword to search for in the local file")
    parser.add_argument("-n", "--number", type=int, default=20, help="Number of results to show (default is 20)")
    parser.add_argument("-o", "--output", help="Save the results as json or txt into a file")
    args = parser.parse_args()

    if not args.keyword:
        parser.print_help()
        exit(-1)

    try:
        main(args.database, args.keyword, args.output, args.number)

    except KeyboardInterrupt:
        print (colored("\n[!] Exiting..\n", "red"))
        exit(-1)

    except Exception as e:
        print(colored(f"\n[!] Error: {e}\n", "red"))
      
