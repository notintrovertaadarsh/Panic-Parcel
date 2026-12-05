# Panic-Parcel

## NVIDIA image query

This example calls NVIDIA directly; it does not require LiteLLM or Claude Code.
Install its dependency:

```bash
python -m pip install -r requirements.txt
```

Load `NVIDIA_API_KEY` from your local secret file without printing it, then run:

```bash
set +x
set -a
. "$HOME/.config/nvidia/agent.env"
set +a
python nvidia_image_query.py
```

The script uses the NVIDIA API key from the environment and never stores the key
in the repository.