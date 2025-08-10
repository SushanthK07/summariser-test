#!/usr/bin/env python3
"""
Example usage of the article summarizer

This script demonstrates how to use the main.py script with different input sources:
1. Text files
2. URLs
"""

import subprocess
import sys

def run_summarizer(input_source):
    """Run the summarizer with the given input source"""
    try:
        result = subprocess.run(
            [sys.executable, 'main.py', input_source],
            capture_output=True,
            text=True,
            check=True
        )
        return result.stdout
    except subprocess.CalledProcessError as e:
        print(f"Error running summarizer: {e}")
        print(f"Error output: {e.stderr}")
        return None

def main():
    print("=== Article Summarizer Examples ===\n")
    
    # Example 1: Using a text file
    print("1. Summarizing from text file:")
    print("-" * 40)
    result = run_summarizer("./data/article_1.txt")
    if result:
        print(result)
    
    print("\n" + "="*60 + "\n")
    
    # Example 2: Using a URL
    print("2. Summarizing from URL:")
    print("-" * 40)
    # Using a BBC news article as an example
    url = "https://www.bbc.com/news/articles/cdxy5p9xwx1o"
    result = run_summarizer(url)
    if result:
        print(result)
    
    print("\n=== Usage Instructions ===")
    print("To use the summarizer:")
    print("1. With a text file: python3 main.py path/to/file.txt")
    print("2. With a URL: python3 main.py https://example.com/article")
    print("3. With default file: python3 main.py")

if __name__ == "__main__":
    main()

