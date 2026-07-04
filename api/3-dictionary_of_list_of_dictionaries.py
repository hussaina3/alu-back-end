#!/usr/bin/python3
"""Script that exports all employees' TODO list data
to a single JSON file."""
import json
import requests


def main():
    """main function"""
    users_url = 'https://jsonplaceholder.typicode.com/users'
    todos_url = 'https://jsonplaceholder.typicode.com/todos'

    users = requests.get(users_url).json()
    todos = requests.get(todos_url).json()

    all_data = {}
    for user in users:
        user_id = user.get('id')
        username = user.get('username')
        task_list = []
        for todo in todos:
            if todo.get('userId') == user_id:
                task_list.append({
                    "username": username,
                    "task": todo.get('title'),
                    "completed": todo.get('completed')
                })
        all_data[str(user_id)] = task_list

    with open("todo_all_employees.json", 'w') as json_file:
        json.dump(all_data, json_file)


if __name__ == "__main__":
    main()
