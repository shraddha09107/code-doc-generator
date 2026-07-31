from datasets import load_dataset

def load_data(language="python"):
    dataset = load_dataset("code_search_net", language)
    dataset.save_to_disk("data/raw")
    return dataset

if __name__ == "__main__":
    load_data()