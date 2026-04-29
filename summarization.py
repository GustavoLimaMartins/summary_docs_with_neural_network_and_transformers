from docx import Document
from transformers import AutoModelForSeq2SeqLM, AutoTokenizer
import os

MODEL_NAME = os.environ.get("SUMMARY_MODEL", "facebook/bart-large-cnn")
tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
model = AutoModelForSeq2SeqLM.from_pretrained(MODEL_NAME)

def read_docx(file_path):
    doc = Document(file_path)
    full_text = []
    for para in doc.paragraphs:
        full_text.append(para.text)
    return '\n'.join(full_text)

def split_text_into_chunks(text, max_tokens=900):
    chunks = []
    current = ""
    for paragraph in text.split("\n"):
        paragraph = paragraph.strip()
        if not paragraph:
            continue

        candidate = f"{current}\n{paragraph}".strip() if current else paragraph
        if len(tokenizer.encode(candidate)) <= max_tokens:
            current = candidate
            continue

        if current:
            chunks.append(current)
            current = ""

        if len(tokenizer.encode(paragraph)) <= max_tokens:
            current = paragraph
            continue

        sentences = paragraph.split(". ")
        temp = ""
        for sentence in sentences:
            sentence = sentence.strip()
            if not sentence:
                continue
            if not sentence.endswith("."):
                sentence += "."
            candidate_sentence = f"{temp} {sentence}".strip() if temp else sentence
            if len(tokenizer.encode(candidate_sentence)) <= max_tokens:
                temp = candidate_sentence
            else:
                if temp:
                    chunks.append(temp)
                temp = sentence
        if temp:
            chunks.append(temp)

    if current:
        chunks.append(current)

    return chunks


def summarize_text(text, max_length=150, min_length=30, do_sample=False):
    chunks = split_text_into_chunks(text)
    summaries = []

    for chunk in chunks:
        inputs = tokenizer(chunk, return_tensors="pt", max_length=1024, truncation=True)
        summary_ids = model.generate(
            **inputs,
            max_length=max_length,
            min_length=min_length,
            do_sample=do_sample,
        )
        summaries.append(tokenizer.decode(summary_ids[0], skip_special_tokens=True))

    combined = "\n".join(summaries)
    if len(chunks) == 1:
        return combined

    inputs = tokenizer(combined, return_tensors="pt", max_length=1024, truncation=True)
    final_ids = model.generate(
        **inputs,
        max_length=max_length,
        min_length=min_length,
        do_sample=do_sample,
    )
    return tokenizer.decode(final_ids[0], skip_special_tokens=True)

def save_summary_to_txt(summary, output_path):
    with open(output_path, 'w') as f:
        f.write(summary)

def main():
    input_file = 'CbJr.docx'  # Path to your input .docx file
    output_file = 'summaryCbJr.txt'  # Path to save the summary

    if not os.path.exists(input_file):
        print(f"Input file {input_file} does not exist.")
        return

    text = read_docx(input_file)
    summary = summarize_text(text)
    save_summary_to_txt(summary, output_file)
    print(f"Summary saved to {output_file}")

if __name__ == "__main__":
    main()
