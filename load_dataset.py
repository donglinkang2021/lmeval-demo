from datasets import load_dataset

# ...existing code...
data_paths = [
    # eval datasets
    # {'path': 'AI-MO/aimo-validation-amc', 'split': 'train'},
    # {'path': 'AI-MO/aimo-validation-aime', 'split': 'train'},
    # {'path': 'opencompass/AIME2025', 'name': 'AIME2025-I', 'split': 'test'},
    # {'path': 'opencompass/AIME2025', 'name': 'AIME2025-II', 'split': 'test'},
    # {'path': 'qwedsacf/competition_math', 'split': 'train'},
    # {'path': 'openai/gsm8k', 'name': 'main', 'split': 'test'},
    # {'path': 'HuggingFaceH4/MATH-500', 'split': 'test'},
    {'path': 'cais/mmlu', 'name': 'world_religions', 'split': 'test'},
]

for data_args in data_paths:
    print(f"Loading dataset from {data_args['path']}...")
    raw_dataset = load_dataset(**data_args)
    print(raw_dataset)
    print(raw_dataset[0])
