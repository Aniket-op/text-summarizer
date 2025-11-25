def summarize_text(text):
    """
    Summarizes the input text with character count
    """
    sentences = text.split('.')
    summary = sentences[0] + '.'
    char_count = len(summary)
    return f"{summary} [Characters: {char_count}]"

if __name__ == "__main__":
    sample_text = "This is a sample text. It has multiple sentences. This tool will summarize it."
    print(summarize_text(sample_text))
