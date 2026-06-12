from langchain_ollama import OllamaLLM

model = OllamaLLM(model="gemma2:2b")

def summarise_article(articles):
    summarised = []

    for article in articles:
        try:
            prompt = f"""
Summarise this article in exactly 1 sentence.
Maximum 25 words.

Title: {article['title']}
Content: {article['summary']}

Summary:
"""
            result = model.invoke(prompt).strip()

            if len(result.split()) > 35:
                result = article["summary"][:150]

            article["summary"] = result
            summarised.append(article)

        except Exception as e:
            print(f"Summarise failed: {e}")
            summarised.append(article)

    print(f"Summarised {len(summarised)} articles!")
    return summarised