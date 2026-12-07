from datetime import datetime
from pathlib import Path

def save_to_file(data: str, file_path: Path, is_add_timestamp: bool) -> None:
    """
    Save data to a file with a timestamp in the filename.

    Args:
        data (str): The data to be saved.
        file_path (Path): The path to save the file.
        is_add_timestamp (bool): Whether to add a timestamp to the filename.
    """
    if is_add_timestamp:
        # Create a timestamp
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        # Create the full filename with timestamp
        full_filename = f"{file_path.stem}_{timestamp}{file_path.suffix}"
        file_path = file_path.parent / full_filename

    # Write data to the file
    with file_path.open('w') as file:
        file.write(data)

    print(f"Data saved to {file_path}")
