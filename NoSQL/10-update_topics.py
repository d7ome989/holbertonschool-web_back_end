#!/usr/bin/env python3
"""Module that updates the topics of school documents."""


def update_topics(mongo_collection, name, topics):
    """Replace the topics of every school document with the given name."""
    mongo_collection.update_many({"name": name}, {"$set": {"topics": topics}})
