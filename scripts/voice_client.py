#!/usr/bin/env python3
"""TryAllAPI 语音 Agent 辅助脚本：核对模型支持端点与文本侧编排。

用法：
    export TRYALLAPI_KEY="你的密钥"
    python scripts/voice_client.py --list-models
    python scripts/voice_client.py --orchestrate "设计改签电话助手的意图表和兜底话术"

说明：
    音频/实时模型（TTS / STT / realtime / Async speech）多使用专用端点；
    请以 https://xianyu110.github.io/tryallapi-hub/models/<model>.html 列出的支持端点为准。
    本脚本的 --orchestrate 仅调用文本侧 OpenAI 兼容 chat completions，用于编排、质检与话术生成。
"""
import argparse
import json
import os
import urllib.request

BASE = os.environ.get("TRYALLAPI_BASE_URL", "https://tryallapi.com/v1")
KEY = os.environ.get("TRYALLAPI_KEY", "")
ORCHESTRATOR = os.environ.get("TRYALLAPI_ORCHESTRATOR", "gemini-helium")

VOICE_IDS = [
    "qwen3.8-omni-flash-realtime", "gemini-3.8-flash-tts", "eleven_v4_turbo",
    "eleven_flash_v2_5", "scribe_v3", "scribe_v2", "speech-2.8-hd",
    "speech-2.8-turbo", "MiniMax-Voice-Design",
]


def list_models():
    if not KEY:
        raise SystemExit("请先设置 TRYALLAPI_KEY")
    req = urllib.request.Request(
        BASE.rstrip("/") + "/models",
        headers={"Authorization": "Bearer " + KEY, "Accept": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    ids = {m.get("id") for m in data.get("data", [])}
    for mid in VOICE_IDS:
        print(f"{'OK ' if mid in ids else 'N/A'} {mid}  https://xianyu110.github.io/tryallapi-hub/models/{mid}.html")


def orchestrate(prompt):
    if not KEY:
        raise SystemExit("请先设置 TRYALLAPI_KEY")
    from openai import OpenAI
    client = OpenAI(api_key=KEY, base_url=BASE)
    resp = client.chat.completions.create(
        model=ORCHESTRATOR,
        messages=[
            {"role": "system", "content": "你是语音 Agent 架构师，输出状态机、话术与验收清单，并标注需人工确认的合规点。"},
            {"role": "user", "content": prompt},
        ],
    )
    print(resp.choices[0].message.content)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--list-models", action="store_true", help="核对语音模型是否在账号可用列表中")
    p.add_argument("--orchestrate", metavar="PROMPT", help="调用文本侧编排模型")
    a = p.parse_args()
    if a.list_models:
        list_models()
    elif a.orchestrate:
        orchestrate(a.orchestrate)
    else:
        p.print_help()
