from transformers import pipeline, AutoTokenizer, AutoModelForCausalLM

# Path to your downloaded local model
model_path = "./models/local_smol_model/"

# Load tokenizer and model
tokenizer = AutoTokenizer.from_pretrained(model_path)
model = AutoModelForCausalLM.from_pretrained(model_path)

# Create pipeline
pipe = pipeline("text-generation", model=model, tokenizer=tokenizer)

# Sample prompt
prompt = "Extract the invoice number and total amount from the text below:\n\nInvoice Number: INV-2024-001\nTotal: $153.45"

# Run inference
output = pipe(prompt, max_new_tokens=100, do_sample=False)

# Print only the generated part
print("Model Output:\n")
print(output[0]["generated_text"])
