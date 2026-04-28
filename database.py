import psycopg2

# načítanie credentials
credentials = {}
with open("credential.txt") as f:
    for line in f:
        key, value = line.strip().split("=")
        credentials[key] = value

def get_connection():
    return psycopg2.connect(
        host=credentials["host"],
        database=credentials["database"],
        user=credentials["user"],
        password=credentials["password"]
    )
