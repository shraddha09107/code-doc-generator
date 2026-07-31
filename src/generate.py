from transformers import RobertaTokenizer, T5ForConditionalGeneration

tokenizer = RobertaTokenizer.from_pretrained("models/codet5-doc-model")
model = T5ForConditionalGeneration.from_pretrained("models/codet5-doc-model")

def generate_doc(code_snippet):
    inputs = tokenizer(code_snippet, return_tensors="pt", truncation=True, max_length=256)
    output = model.generate(**inputs, max_length=64, num_beams=4)
    return tokenizer.decode(output[0], skip_special_tokens=True)

if __name__ == "__main__":
    test_code = """
def calculate_area(radius):
    return 3.14159 * radius * radius
"""
    print(generate_doc(test_code))