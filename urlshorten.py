#!/usr/bin/env python3
"""urlshorten - URL shortener using is.gd API. Zero deps."""
import sys,urllib.request,urllib.parse
def shorten(url):
    api=f'https://is.gd/create.php?format=simple&url={urllib.parse.quote(url,safe="")}'
    return urllib.request.urlopen(api).read().decode().strip()
def main():
    for url in sys.argv[1:]:
        try:print(f'{shorten(url)}  ←  {url}')
        except Exception as e:print(f'Error: {e}')
if __name__=='__main__':main()
