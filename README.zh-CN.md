<p align="center"><img src="logo.svg" width="64" height="64" alt="MartLLM"></p>

# MartLLM（简体中文）

[English](README.md) · 简体中文

*原名 UberLLM：同一个服务，账户和 API Key 不变，旧的 uberllm.dev 地址继续可用。*

[MartLLM](https://martllm.com/zh) 是一个 AI 模型 API 市场：对话、图片、视频、音乐和语音。
一个 API Key，调用一个兼容 OpenAI 和 Anthropic 的接口。每次请求由该模型的第三方推理服务商处理，
按该服务商实际收取的价格计费。

- 请求不收 MartLLM 手续费。用银行卡充值收取 5.5% + $0.50。
- 预付费。账户从 $0 开始；失败的请求不收费，额度永不过期。
- Base URL：`https://api.martllm.com/v1`（OpenAI 格式）或 `https://api.martllm.com`（Anthropic 格式）。
- 全部模型和实时价格：<https://martllm.com/zh/models>
- 文档：<https://martllm.com/zh/docs>

## 价格对比

DeepSeek V4.1 Flash（每百万 token，2026 年 12 月 6 日实时数据）：官方价 输入 $0.30 / 输出 $1.20；
MartLLM 上买家近 7 天平均实付 输入 $0.0456 / 输出 $0.1887。实时价格：
<https://martllm.com/zh/models/deepseek/deepseek-v4.1-flash>

Seedance 2.5 视频，按成片每秒计费。其他平台为其公开标价（2026 年 11 月 28–29 日核对，不含注册优惠）；
MartLLM 为 2026 年 12 月 5 日的实时市场价。两边都不含银行卡和充值手续费。
带核对日期的实时表格：<https://martllm.com/zh/seedance-2-5-api-price>

| 模型 | MartLLM | VidLab | Replicate | ByteDance（官方） | Runway API | PiAPI |
|---|---|---|---|---|---|---|
| Seedance 2.5，480p | **$0.0794/秒** | $0.09/秒 | $0.1028/秒 | $0.103/秒 | $0.20/秒 | $0.15/秒 |
| Seedance 2.5，720p | **$0.1786/秒** | $0.21/秒 | $0.2312/秒 | $0.231/秒 | $0.30/秒 | $0.35/秒 |

更多价格对比（每页都列出各家自己的价格和核对日期）：

- [最低价 DeepSeek API](https://martllm.com/zh/cheapest-deepseek-api) · [DeepSeek API 价格](https://martllm.com/zh/answers/deepseek-api-pricing) · [DeepSeek API Key 怎么获取](https://martllm.com/zh/answers/deepseek-api-key)
- [最低价 Gemini API](https://martllm.com/zh/cheapest-gemini-api) · [最低价 GPT API](https://martllm.com/zh/cheapest-gpt-api) · [最低价 Qwen API](https://martllm.com/zh/cheapest-qwen-api)
- [最低价 Kimi API](https://martllm.com/zh/cheapest-kimi-api) · [最低价 Grok API](https://martllm.com/zh/cheapest-grok-api)
- [最低价 Seedance API](https://martllm.com/zh/cheapest-seedance-api) · [最低价 Kling API](https://martllm.com/zh/cheapest-kling-api) · [视频 API 价格](https://martllm.com/zh/video-api-pricing)
- [OpenRouter 替代方案](https://martllm.com/zh/openrouter-alternative) · [一个 API 调用文本、图片、视频](https://martllm.com/zh/one-api-for-text-image-video)

## 获取 API Key

在 <https://martllm.com/zh> 用邮箱登录（发送验证码，无需密码），充值后在 **控制台 → Keys** 创建 Key。Key 以 `ull_` 开头。

## 三行代码接入（OpenAI SDK）

```python
from openai import OpenAI
client = OpenAI(base_url="https://api.martllm.com/v1", api_key="ull_...")
print(client.chat.completions.create(model="deepseek/deepseek-v4.1-flash",
      messages=[{"role": "user", "content": "你好"}]).choices[0].message.content)
```

已有 OpenAI 代码只需改 `base_url` 和 `api_key`，模型 ID 见 <https://martllm.com/zh/models>。

## 在编程助手里使用（MCP）

本仓库同时是 Claude Code 插件、Codex 插件、Gemini CLI 扩展和 Agent Skill，都会接入 MartLLM 托管的 MCP 服务器
（`https://api.martllm.com/mcp`，Streamable HTTP，用 `Authorization: Bearer ull_...` 认证）。

```sh
# Claude Code
claude mcp add --transport http uberllm https://api.martllm.com/mcp --header "Authorization: Bearer ull_..."
# Gemini CLI
gemini extensions install https://github.com/al-global-tech/martllm
# 任意读取 Agent Skills 的助手（Claude Code、Codex、Cursor、OpenCode…）
npx skills add al-global-tech/martllm
```

Cursor、Cline、VS Code、Claude Desktop 等的配置见英文 [README](README.md#install-in-your-coding-agent)，
完整说明：<https://martllm.com/zh/docs/mcp>
