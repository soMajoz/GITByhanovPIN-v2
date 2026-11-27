"""Trunk-based example: an unfinished export stays hidden by default."""
import os


def available_features():
    features = ["authentication"]
    if os.getenv("ENABLE_BETA_EXPORT", "false").lower() == "true":
        features.append("beta_export")
    return features
