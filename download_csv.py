import os
import urllib.request

class CSVDownloader:
    def __init__(self):
        pass

    def download(self, url, path_to_download="data"):
        # Ensure directory exists
        if not os.path.exists(path_to_download):
            os.makedirs(path_to_download)

        # Extract filename from URL
        filename = url.split("/")[-1]
        file_path = os.path.join(path_to_download, filename)

        # Download file
        try:
            urllib.request.urlretrieve(url, file_path)
            print(f"File downloaded successfully: {file_path}")
        except Exception as e:
            print(f"Download failed: {e}")

# Example usage
if __name__ == "__main__":
    url = "https://raw.githubusercontent.com/datasciencedojo/datasets/refs/heads/master/titanic.csv"
    obj = CSVDownloader()
    obj.download(url, path_to_download="data")