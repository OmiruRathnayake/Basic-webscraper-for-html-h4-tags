import requests
from bs4 import BeautifulSoup
from tabulate import tabulate

url = input("url: ")
site = requests.get(url)
html = site.text
soup = BeautifulSoup(html, "html.parser")
# print(soup.get_text())

if url.endswith("/"):
    n = url.rfind("/")
    url = url[:n]
    print(url)

for index, price in enumerate(soup.find_all("h4")):
    if not index.__mod__(2):
        x = price.get_text().strip()
    if index.__mod__(2):
        print(f"{price.get_text().strip()} = {x}")

try:
    mydict = {}
    for data in soup.find_all("th"):
        mydict.update({data.get_text(): ''})
    # print(mydict)

    keys = list(mydict.keys())
    fcolumn = []
    scolumn = []
    tcolumn = []
    fourth_column = []
    for index, data in enumerate(soup.find_all("td")):
        if index % 4 == 0:
            fcolumn.append(data.get_text())

        elif index % 4 == 1:
            scolumn.append(data.get_text())

        elif index % 4 == 2:
            tcolumn.append(data.get_text())

        elif index % 4 == 3:
            fourth_column.append(data.get_text())

        else:
            print("something went wrong")

    mydict[keys[0]] = fcolumn
    mydict[keys[1]] = scolumn
    mydict[keys[2]] = tcolumn
    mydict[keys[3]] = fourth_column
    # print(mydict)
    print(tabulate(mydict, mydict.keys(), tablefmt="simple"))
except:
    print("\nno price table")
# table_headers = []
# for header in soup.find_all('th'):
#    table_headers.append(header.get_text())
# print(table_headers)
#
# information = []
# for index,data in enumerate(soup.find_all('td')):
#    information.append(data.get_text())
# print(information)

# print(tabulate(information,table_headers,tablefmt='grid'))
"""
print()
x = []
for link in soup.find_all("a"):
    x.append(link.get('href'))
#print(x)
    print(link.get('href'))
print(x)
i = url.rfind("/")
print(i)
print()
for index,data in enumerate(x):
    print(f"{index}={data}")
branches = x[11:16]
#branches.append(x[11:23])
print(branches)"""
