# TODO:
# 1) GET https://jsonplaceholder.typicode.com/posts/1
# 2) Print the response JSON and specifically print the "title" field.

import requests

def main():
    response = requests.get("https://jsonplaceholder.typicode.com/posts/1")
    print(response.json())
    print("Title:", response.json().get("title"))

if __name__ == "__main__":
    main()
