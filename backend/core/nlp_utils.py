from transformers import pipeline

summarizer = pipeline("summarization", model="facebook/bart-large-cnn")

def summarize_description(text, max_length=100, min_length=30):
    if not text or len(text.strip()) == 0:
        return "No description provided."
    if len(text.split()) < 30:
        return text  # Return as-is if too short
    if len(text) > 1000:
        text = text[:1000]

    try:
        summary = summarizer(text, max_length=max_length, min_length=min_length, do_sample=False)
        return summary[0]['summary_text']
    except Exception as e:
        print(f"Summarization error: {e}")
        return "Summary generation failed."

