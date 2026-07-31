from transformers import T5ForConditionalGeneration, Seq2SeqTrainer, Seq2SeqTrainingArguments
from datasets import load_from_disk
from src.preprocess import preprocess_dataset

def main():
    dataset = load_from_disk("data/raw")
    tokenized = preprocess_dataset(dataset)

    # Use a small subset first to test quickly
    train_data = tokenized["train"].select(range(5000))
    val_data = tokenized["validation"].select(range(500))

    model = T5ForConditionalGeneration.from_pretrained("Salesforce/codet5-base")

    args = Seq2SeqTrainingArguments(
        output_dir="models/codet5-doc-model",
        per_device_train_batch_size=8,
        per_device_eval_batch_size=8,
        num_train_epochs=3,
        learning_rate=5e-5,
        predict_with_generate=True,
        fp16=True,
        logging_steps=50,
        save_strategy="epoch",
        eval_strategy="epoch"
    )

    trainer = Seq2SeqTrainer(
        model=model,
        args=args,
        train_dataset=train_data,
        eval_dataset=val_data
    )

    trainer.train()
    model.save_pretrained("models/codet5-doc-model")

if __name__ == "__main__":
    main()