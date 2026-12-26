#!/usr/bin/env python3
"""Module that displays stats about Nginx logs stored in MongoDB."""
from pymongo import MongoClient


def log_stats(collection):
    """Print the number of logs, the count per method and status checks."""
    print("{} logs".format(collection.count_documents({})))
    print("Methods:")
    for method in ["GET", "POST", "PUT", "PATCH", "DELETE"]:
        count = collection.count_documents({"method": method})
        print("\tmethod {}: {}".format(method, count))
    status = collection.count_documents({"method": "GET", "path": "/status"})
    print("{} status check".format(status))


if __name__ == "__main__":
    client = MongoClient("mongodb://127.0.0.1:27017")
    log_stats(client.logs.nginx)
