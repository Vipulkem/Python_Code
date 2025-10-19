''' Match Case introduce in python 2.10
    - it is simmilar to switch statement found in outhe rprogramming language
    - the basic syntac of the match statement involves matching a variable against several cases using the case keyword
'''


def http_status(status):
    match status:
        case 200:
            return "OK"
        case 404:
            return "Not Found"
        case 500:
            return "internet server error"
        case _:   # _ is like else condition
            return "Unknown Status"
    

print(http_status(200))
print(http_status(404))
print(http_status(500))
print(http_status(64554))
