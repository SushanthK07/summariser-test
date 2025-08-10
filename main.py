from transformers import pipeline
import sys
from utils import fetch_article_from_url, read_article_from_file, is_url

def main():
    # Initialize the summarizer
    summarizer = pipeline(task='summarization', model='facebook/bart-large-cnn')

    # Get input source (URL or file path)
    if len(sys.argv) > 1:
        input_source = sys.argv[1]
    else:
        # Default to the existing file
        input_source = './data/article_1.txt'

    # Determine if input is URL or file and fetch content
    if is_url(input_source):
        print(f"Fetching article from URL: {input_source}")
        article = fetch_article_from_url(input_source)
    else:
        print(f"Reading article from file: {input_source}")
        article = read_article_from_file(input_source)

    if article is None:
        print("Failed to get article content. Exiting.")
        return

    # Print first 200 characters of the article
    print(f"Article: {article[:200]}...\n")

    # Summarize the article
    summary = summarizer(article, max_length=500, min_length=100, do_sample=False)
    print("\nSummary:")
    print(summary)

if __name__ == "__main__":
    main()
