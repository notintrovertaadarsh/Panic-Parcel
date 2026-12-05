import os

import requests


INVOKE_URL = "https://integrate.api.nvidia.com/v1/chat/completions"
IMAGE_URL = "https://assets.ngc.nvidia.com/products/api-catalog/phi-3-5-vision/example1b.jpg"


def main() -> None:
    api_key = os.environ.get("NVIDIA_API_KEY")
    if not api_key:
        raise SystemExit("NVIDIA_API_KEY is not set. Load it from your local secret file first.")

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Accept": "text/event-stream",
    }
    payload = {
        "messages": [
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": "What is in this image?"},
                    {"type": "image_url", "image_url": {"url": IMAGE_URL}},
                ],
            }
        ],
        "model": "moonshotai/kimi-k3.1-pro",
        "max_tokens": 16384,
        "seed": 0,
        "stream": True,
        "reasoning_effort": "low",
    }

    with requests.post(INVOKE_URL, headers=headers, json=payload, stream=True, timeout=(10, 180)) as response:
        response.raise_for_status()
        for line in response.iter_lines(decode_unicode=True):
            if line:
                print(line)


if __name__ == "__main__":
    main()
