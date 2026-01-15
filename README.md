# Learn lm-eval

Try to use the lm-eval to evaluate models.

```bash
uv init .
uv python pin 3.11
# uv add lm-eval # this way can not install the latest lm-eval so that can not use `lm-eval ls`
```

```bash
git clone --depth 1 https://github.com/EleutherAI/lm-evaluation-harness
# cd lm-evaluation-harness
# pip install -e .
# maybe this also works, uv add "lm-eval @ git+https://github.com/EleutherAI/lm-evaluation-harness"
uv add --editable ./lm-evaluation-harness
uv add accelerate transformers datasets
```

```bash
# Qwen/Qwen2.5-1.5B-Instruct
uv run lm_eval --model hf \
    --model_args pretrained=Qwen/Qwen2.5-1.5B-Instruct \
    --tasks mmlu,hellaswag,copa,piqa,arc_easy,openbookqa,winogrande,boolq,sciq,truthfulqa_mc1,truthfulqa_mc2,gpqa_diamond_zeroshot,super-glue-lm-eval-v1 \
    --batch_size 16
```

## Use the openai api to evaluate

To launch a sglang server

```bash
# model="Qwen/Qwen2.5-1.5B-Instruct"
model="Qwen/Qwen3-0.6B-Base"
uv run -m sglang.launch_server \
    --model-path $MODELSCOPE_CACHE/models/$model \
    --served-model-name $model \
    --dp 2 --tp 2
```

```bash
HF_HUB_OFFLINE=1 uv run lm_eval --model local-completions \
    --tasks mmlu,hellaswag,copa,piqa,arc_easy,openbookqa,winogrande,boolq,sciq,truthfulqa_mc1,truthfulqa_mc2,gpqa_diamond_zeroshot,super-glue-lm-eval-v1 \
    --model_args model=Qwen/Qwen3-0.6B-Base,base_url=http://127.0.0.1:30000/v1/completions,tokenized_requests=False,num_concurrent=256 \
    --output_path ./results --log_samples
```

> Cost about 22 min

# Use accelerate

```bash
HF_HUB_OFFLINE=1 uv run accelerate launch -m lm_eval --model hf \
    --tasks mmlu,hellaswag,copa,piqa,arc_easy,openbookqa,winogrande,boolq,sciq,truthfulqa_mc1,truthfulqa_mc2,gpqa_diamond_zeroshot,super-glue-lm-eval-v1 \
    --model_args pretrained=$MODELSCOPE_CACHE/models/Qwen/Qwen3-0.6B-Base \
    --output_path ./results --log_samples
```

> Cost about 22 min either
