from duckduckgo_search import DDGS

def research_topic(query):
    results = []

    with DDGS() as ddgs:
        search_results = ddgs.text(query, max_results=5)

        for r in search_results:
            results.append({
                "title": r["title"],
                "body": r["body"],
                "link": r["href"]
            })

    return results
