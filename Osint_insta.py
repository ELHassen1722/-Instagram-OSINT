import webbrowser
import urllib.parse

def deep_osint_search():
    target = input("Enter target username for deep search: ").strip()
    
    if not target:
        print("Error: No username entered.")
        return

    search_tasks = [
        {
            "engine": "Google (General/Comments)",
            "url": "https://www.google.com/search?q=",
            "query": f'site:instagram.com "{target}" -site:instagram.com/{target}'
        },
        {
            "engine": "Yandex (Extreme Tracking/Images)",
            "url": "https://yandex.com/search/?text=",
            "query": f'"{target}" site:instagram.com'
        },
        {
            "engine": "Bing (Cached Pages)",
            "url": "https://www.bing.com/search?q=",
            "query": f'instagr.am "{target}"'
        },
        {
            "engine": "DuckDuckGo (Privacy/Unfiltered)",
            "url": "https://duckduckgo.com/?q=",
            "query": f'"{target}" instagram'
        },
        {
            "engine": "Social Searcher (Live Mentions)",
            "url": "https://www.social-searcher.com/search-users/?q=",
            "query": target
        }
    ]

    print(f"\nStarting cross-engine search for: {target}")
    print("-" * 50)

    for task in search_tasks:
        encoded_query = urllib.parse.quote(task['query'])
        full_url = task['url'] + encoded_query
        print(f"Checking {task['engine']}...")
        webbrowser.open(full_url)

    print("\nProcess complete. Check the opened tabs in your browser.")

if __name__ == "__main__":
    deep_osint_search()