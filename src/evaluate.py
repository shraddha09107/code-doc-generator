import evaluate

bleu = evaluate.load("bleu")
rouge = evaluate.load("rouge")

def evaluate_model(predictions, references):
    bleu_score = bleu.compute(predictions=predictions, references=[[r] for r in references])
    rouge_score = rouge.compute(predictions=predictions, references=references)
    return {"bleu": bleu_score, "rouge": rouge_score}