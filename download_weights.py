"""Download the pretrained .pth weights used by Bifurcation_Again.ipynb.

    python download_weights.py            # all weights into the current folder
    python download_weights.py tts_gan    # only files whose name contains "tts_gan"
"""
import json
import sys
import urllib.request

RELEASE = "https://api.github.com/repos/avokhuese/bifurcationGAN/releases/tags/weights-v1"

def main() -> None:
    pattern = sys.argv[1] if len(sys.argv) > 1 else ""
    with urllib.request.urlopen(RELEASE) as r:
        assets = json.load(r)["assets"]
    for a in assets:
        if pattern in a["name"]:
            print(f"downloading {a['name']} ({a['size'] / 1e6:.1f} MB)")
            urllib.request.urlretrieve(a["browser_download_url"], a["name"])

if __name__ == "__main__":
    main()
