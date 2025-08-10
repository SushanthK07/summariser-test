# Article Summarizer

A Python application that uses Hugging Face's BART model to summarize articles from both text files and URLs.

## Features

- **Text File Support**: Read and summarize articles from local text files
- **URL Support**: Fetch and summarize articles directly from web URLs
- **Automatic Detection**: Automatically detects whether input is a URL or file path
- **Web Scraping**: Intelligently extracts article content from web pages
- **Error Handling**: Robust error handling for network issues and file operations

## Installation

1. Clone or download this repository
2. Create a virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Basic Usage

```bash
# Summarize the default article file
python3 main.py

# Summarize a specific text file
python3 main.py path/to/article.txt

# Summarize an article from a URL
python3 main.py https://example.com/article-url
```

### Examples

```bash
# Summarize the included sample article
python3 main.py ./data/article_1.txt

# Summarize a news article from BBC
python3 main.py https://www.bbc.com/news/articles/cdxy5p9xwx1o

# Run example demonstrations
python3 example_usage.py
```

## How It Works

1. **Input Detection**: The script automatically detects if the input is a URL or file path
2. **Content Extraction**:
   - For files: Reads the text content directly
   - For URLs: Fetches the webpage and extracts article text using BeautifulSoup
3. **Text Cleaning**: Removes HTML tags, scripts, and excessive whitespace
4. **Summarization**: Uses the BART-large-CNN model to generate a concise summary

## Dependencies

- `transformers`: Hugging Face transformers library for the BART model
- `torch`: PyTorch for model inference
- `requests`: HTTP library for fetching web content
- `beautifulsoup4`: HTML parsing for web scraping
- `langchain`: Additional NLP capabilities (optional)

## Model Information

The application uses the `facebook/bart-large-cnn` model, which is specifically trained for summarization tasks and performs well on news articles and general text content.

## Error Handling

The application includes comprehensive error handling for:

- Network connectivity issues
- Invalid URLs
- File not found errors
- HTML parsing errors
- Model inference errors

## Limitations

- Web scraping may not work perfectly on all websites due to different HTML structures
- Some websites may block automated requests
- Very long articles may be truncated due to model input limitations
- The quality of summaries depends on the quality and structure of the input text

## Contributing

Feel free to submit issues and enhancement requests!

