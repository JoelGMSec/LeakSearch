<p align="center"><img width=550 alt="LeakSearch" src="https://github.com/JoelGMSec/LeakSearch/blob/main/LeakSearch.png"></p>

# LeakSearch
**LeakSearch** is configured here as an offline-only local search demo. It searches a local text or JSON file for a keyword and can display or export matching lines. The bundled `demo_data.txt` contains clearly synthetic values using the reserved `.invalid` domain; it does not contain real credentials. This demo makes no network queries.


# Requirements
- Python 3 
- Install requirements


# Download
It is recommended to clone the complete repository or download the zip file.
You can do this by running the following command:
```
git clone https://github.com/JoelGMSec/LeakSearch
```


# Offline demo

Install the requirements into the interpreter selected in PyCharm (`py -3 -m pip install -r requirements.txt` from PowerShell, or use PyCharm's interpreter package installer). Create a **Python** run configuration with:

- **Script path:** the repository's `LeakSearch.py`
- **Working directory:** the repository root
- **Script parameters:** `-k example.invalid`

Run the configuration to search the bundled synthetic fixture. The same safe demo can be run from a terminal in the repository root:

```shell
py -3 LeakSearch.py -k example.invalid
```

To search another local text or JSON file, specify its path explicitly:

```shell
py -3 LeakSearch.py -d ".\local-file.txt" -k example.invalid
```

JSON input must contain a `lines` array of strings. Results can be limited with `-n` or saved using `-o results.txt` / `-o results.json`. The bundled fixture is synthetic; only use other local files when you are authorized to inspect their contents.

# Usage
```
  _               _     ____                      _     
 | |    ___  __ _| | __/ ___|  ___  __ _ _ __ ___| |__  
 | |   / _ \/ _` | |/ /\___ \ / _ \/ _` | '__/ __| '_ \ 
 | |__|  __/ (_| |   <  ___) |  __/ (_| | | | (__| | | |
 |_____\___|\__,_|_|\_\|____/ \___|\__,_|_|  \___|_| |_|
                                               
  ------------------- by @JoelGMSec -------------------
  
usage: LeakSearch.py [-h] [-d DATABASE] [-k KEYWORD] [-n NUMBER] [-o OUTPUT]

options:
  -h, --help            show this help message and exit
  -d DATABASE, --database DATABASE
                        Path to a local text or JSON file (defaults to demo_data.txt)
  -k KEYWORD, --keyword KEYWORD
                        Keyword to search for in the local file
  -n NUMBER, --number NUMBER
                        Number of results to show (default is 20)
  -o OUTPUT, --output OUTPUT
                        Save the results as json or txt into a file
```

# License
This project is licensed under the GNU 3.0 license - see the LICENSE file for more details.


# Credits and Acknowledgments
This tool has been created and designed from scratch by Joel Gámez Molina (@JoelGMSec).


# Contact
This software does not offer any kind of guarantee. Its use is exclusive for educational environments and / or security audits with the corresponding consent of the client. I am not responsible for its misuse or for any possible damage caused by it.

For more information, you can find me on Twitter as [@JoelGMSec](https://twitter.com/JoelGMSec) and on my blog [darkbyte.net](https://darkbyte.net).


# Support
You can support my work buying me a coffee:

[<img width=250 alt="buymeacoffe" src="https://cdn.buymeacoffee.com/buttons/v2/default-blue.png">](https://www.buymeacoffee.com/joelgmsec)
