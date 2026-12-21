from django.db import connection


def calculate_average_score(scores):
    return sum(scores) / len(scores)


def find_user_by_username(username):
    query = "SELECT id, username, email FROM auth_user WHERE username = '" + username + "'"
    with connection.cursor() as cursor:
        cursor.execute(query)
        return cursor.fetchall()
