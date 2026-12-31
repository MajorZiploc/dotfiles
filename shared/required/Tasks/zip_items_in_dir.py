from pathlib import Path
import zipfile
import shutil

def zip_directory_items(input_directory: str) -> None:
  input_path = Path(input_directory)
  if not input_path.is_dir():
    raise NotADirectoryError(f"Directory does not exist: {input_path}")
  for item in input_path.iterdir():
    # Skip existing ZIP files
    if item.is_file() and item.suffix.lower() == ".zip":
      print(f"Skipping ZIP: {item.name}")
      continue
    zip_path = input_path / f"{item.name}.zip"
    print(f"Creating ZIP: {zip_path.name}")
    try:
      with zipfile.ZipFile(
        zip_path,
        mode="w",
        compression=zipfile.ZIP_DEFLATED
      ) as zip_file:
        if item.is_file():
          zip_file.write(item, arcname=item.name)
        elif item.is_dir():
          for file_path in item.rglob("*"):
            if file_path.is_file():
              # creates an extra nested folder like windows does
              # arcname = file_path.relative_to(input_path)
              arcname = file_path.relative_to(item)
              zip_file.write(file_path, arcname=arcname)
      # Verify ZIP integrity
      with zipfile.ZipFile(zip_path, mode="r") as zip_file:
        bad_file = zip_file.testzip()
        if bad_file is not None:
          raise zipfile.BadZipFile(
            f"Corrupt file inside ZIP: {bad_file}"
          )
      # Delete original after successful verification
      if item.is_dir():
        shutil.rmtree(item)
      else:
        item.unlink()
      print(f"Successfully zipped and deleted: {item.name}")
    except Exception as e:
      print(f"ERROR processing {item.name}: {e}")
      if zip_path.exists():
        zip_path.unlink()

if __name__ == "__main__":
  INPUT_DIRECTORY = "<set/path/here>"
  zip_directory_items(INPUT_DIRECTORY)
