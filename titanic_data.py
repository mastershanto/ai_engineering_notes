import urllib.request

import utils.transport
import utils.session
url = "https://raw.githubusercontent.com/datasciencedojo/datasets/refs/heads/master/titanic.csv"
urllib.request.urlretrieve(url, "titanic.csv")
print("Download complete!")