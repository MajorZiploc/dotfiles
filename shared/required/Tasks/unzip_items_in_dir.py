from pathlib import Path
import zipfile
import shutil

def unzip_directory_items(input_directory: str) -> None:
  input_path = Path(input_directory)
  if not input_path.is_dir():
    raise NotADirectoryError(f"Directory does not exist: {input_path}")
  for zip_path in input_path.iterdir():
    # Only process ZIP files
    if not zip_path.is_file() or zip_path.suffix.lower() != ".zip":
      continue
    # Create destination directory using ZIP filename
    target_path = input_path / zip_path.stem
    print(f"Extracting: {zip_path.name}")
    try:
      with zipfile.ZipFile(zip_path, mode="r") as zip_file:
        # Verify ZIP integrity
        bad_file = zip_file.testzip()
        if bad_file is not None:
          raise zipfile.BadZipFile(
            f"Corrupt file inside ZIP: {bad_file}"
          )
        # Prevent path traversal attacks
        for member in zip_file.infolist():
          destination = (target_path / member.filename).resolve()
          if not destination.is_relative_to(target_path.resolve()):
            raise ValueError(
              f"Unsafe ZIP path detected: {member.filename}"
            )
        # Extract contents
        zip_file.extractall(target_path)
      # Delete ZIP only after successful extraction
      zip_path.unlink()
      print(f"Successfully extracted and deleted: {zip_path.name}")
    except Exception as e:
      print(f"ERROR processing {zip_path.name}: {e}")
      # Remove incomplete extraction directory
      if target_path.exists():
        shutil.rmtree(target_path)

if __name__ == "__main__":
  INPUT_DIRECTORY = "<set/path/here>"
  unzip_directory_items(INPUT_DIRECTORY)
