#!/usr/bin/python3
"""Script that gets user data (Todo list) from API
and then export the result to JSON file."""
import json
import requests
import sys


def main():
    """main function"""
    user_id = int(sys.argv[1])
    todo_url = 'https://jsonplaceholder.typicode.com/todos'
    user_url = 'https://jsonplaceholder.typicode.com/users/{}'.format(user_id)

    user_name = requests.get(user_url).json().get('username')
    response = requests.get(todo_url)

    task_list = []
    for todo in response.json():
        if todo.get('userId') == user_id:
            task_list.append({
                "task": todo.get('title'),
                "completed": todo.get('completed'),
                "username": user_name
            })

    file_content = {str(user_id): task_list}

    file_name = "{}.json".format(user_id)
    with open(file_name, 'w') as json_file:
        json.dump(file_content, json_file)


if __name__ == "__main__":
    main()
