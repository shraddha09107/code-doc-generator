from transformers import RobertaTokenizer

tokenizer = RobertaTokenizer.from_pretrained("Salesforce/codet5-base")

def preprocess(example):
    code = example["func_code_string"]
    docstring = example["func_documentation_string"]

    model_inputs = tokenizer(code, max_length=256, truncation=True, padding="max_length")
    labels = tokenizer(docstring, max_length=64, truncation=True, padding="max_length")
    model_inputs["labels"] = labels["input_ids"]
    return model_inputs
def preprocess_dataset(dataset):
    return dataset.map(preprocess, remove_columns=dataset["train"].column_names)