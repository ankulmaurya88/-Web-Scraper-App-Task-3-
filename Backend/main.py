# import sys
# import requests

# from bs_parser.parser import parse_with_bs
# from output_handler.save import OutputSaver

# import os

# def run_scraper(url: str):
#     html = requests.get(url).text
#     data = parse_with_bs(html)
#     saver = OutputSaver(data)
#     saver.save_all_formats()
#     return saver.output_dir  


# def main():
#     """
#     Entry point: Accepts a URL and chooses the scraping strategy.
#     """
#     if len(sys.argv) != 2:
#         print("Usage: python main.py <url>")
#         return
    
    

#     url = sys.argv[1]
#     print("[+] Using BeautifulSoup...")
#     html = requests.get(url).text
   
#     data = parse_with_bs(html)

#     # Save data to all formats (Word, Excel, PDF)



#     saver = OutputSaver(data)
#     saver.save_all_formats()
    
#     # save_output(data)
#     print("[✓] Scraping Completed.")

# if __name__ == "__main__":
#     main()




import sys
import requests
import os

from bs_parser.parser import parse_with_bs
from output_handler.save import OutputSaver


def run_scraper(url: str) -> str:
    """
    Scrapes the given URL and saves the output in various formats.
    Returns the output directory path.
    """
    print(f"[+] Fetching content from: {url}")
    html = requests.get(url).text
    data = parse_with_bs(html)
    
    saver = OutputSaver(data)
    saver.save_all_formats()
    return saver.output_dir

    print(f"[✓] Scraping and saving completed. Output folder: {saver.output_dir}")
    return saver.output_dir


def main():
    """
    CLI entry point.
    Usage: python main.py <url>
    """
    if len(sys.argv) != 2:
        print("Usage: python main.py <url>")
        return

    url = sys.argv[1]
    try:
        run_scraper(url)
    except Exception as e:
        print(f"[✗] Error: {e}")


if __name__ == "__main__":
    main()
