from pathlib import Path
import shutil

def copy_files_by_extension(input_directory: str, target_directory: str, extensions: list[str], should_exclude: bool) -> None:
  input_path = Path(input_directory)
  target_path = Path(target_directory)
  # Normalize extensions (e.g. ".py", ".txt")
  extensions_ = {
    ext.lower() if ext.startswith(".") else f".{ext.lower()}"
    for ext in extensions
  }
  if not input_path.is_dir():
    raise NotADirectoryError(f"Input directory does not exist: {input_path}")
  # Create target directory if it doesn't exist
  target_path.mkdir(parents=True, exist_ok=True)
  # Recursively process the entire directory structure
  for current_dir, dirs, files in __import__("os").walk(input_path):
    current_dir = Path(current_dir)
    # Calculate corresponding target directory
    relative_dir = current_dir.relative_to(input_path)
    target_current_dir = target_path / relative_dir
    # Create directory regardless of whether it contains matching files
    target_current_dir.mkdir(parents=True, exist_ok=True)
    # Copy matching files
    for filename in files:
      source_file = current_dir / filename
      if (not should_exclude and source_file.suffix.lower() in extensions_) or (should_exclude and source_file.suffix.lower() not in extensions_):
        target_file = target_current_dir / filename
        shutil.copy2(source_file, target_file)
        print(f"Copied: {source_file} -> {target_file}")

if __name__ == "__main__":
  INPUT_DIRECTORY = r"C:\Source"
  TARGET_DIRECTORY = r"C:\Destination"
  EXTENSIONS = [
    ".py",
    ".txt",
    ".json",
    ".xml",
    ".yaml",
    ".yml"
  ]
  copy_files_by_extension(
    INPUT_DIRECTORY,
    TARGET_DIRECTORY,
    EXTENSIONS,
    False
  )
