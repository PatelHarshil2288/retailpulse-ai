"""Validate and load the active browser-session dataset for analysis pages."""

from src.data_profiling import profile_dataset
from src.pages.data_workspace import deserialize_workspace_dataset


def load_workspace_profile(dataset_store):
    """Return the active dataset, profile and name without caching the data."""
    if not isinstance(dataset_store, dict):
        raise ValueError("The uploaded workspace store is invalid.")
    if "error" in dataset_store:
        raise ValueError(str(dataset_store["error"]))
    filename = dataset_store.get("filename")
    if not isinstance(filename, str) or not filename.strip():
        raise ValueError("The uploaded dataset filename is invalid.")
    data = deserialize_workspace_dataset(dataset_store.get("payload"))
    return data, profile_dataset(data), filename
