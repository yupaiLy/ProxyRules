# ProxyRules

[![规则校验](https://github.com/yupaiLy/ProxyRules/actions/workflows/validate.yml/badge.svg)](https://github.com/yupaiLy/ProxyRules/actions/workflows/validate.yml)

Loon 和 Surge 共用以下域名列表。每个客户端在本地指定策略和节点。OpenAI、Anthropic 和 Google AI 可以跟随「海外 AI」，也可以单独切换。

| 规则 | 策略 | 覆盖范围 |
| --- | --- | --- |
| [Direct](Rules/Direct.list) | DIRECT | 国内 AI、常用国内服务及验证码 |
| [OpenAI](Rules/OpenAI.list) | OpenAI | ChatGPT、Codex、API 与静态资源 |
| [Anthropic](Rules/Anthropic.list) | Anthropic | Claude、Claude Code 与 API |
| [GoogleAI](Rules/GoogleAI.list) | Google AI | Gemini、AI Studio、NotebookLM 等 |
| [OverseasAI](Rules/OverseasAI.list) | 海外 AI | Copilot、Cursor、Grok、Perplexity 等 |

[策略图标与来源](Icons/README.md)

## 接入

先建立对应策略组，或把示例中的策略名改成本地名称。把这些订阅放在会匹配相同域名的通用规则之前，例如 Google、Microsoft、Cloudflare 和流媒体。原有本地例外优先。首次下载成功后再清理重复的本地条目。

### Loon

添加到现有的 `[Remote Rule]` 段。

```ini
https://raw.githubusercontent.com/yupaiLy/ProxyRules/main/Rules/Direct.list, policy=DIRECT, tag=ProxyRules-Direct, enabled=true
https://raw.githubusercontent.com/yupaiLy/ProxyRules/main/Rules/OpenAI.list, policy=OpenAI, tag=ProxyRules-OpenAI, enabled=true
https://raw.githubusercontent.com/yupaiLy/ProxyRules/main/Rules/Anthropic.list, policy=Anthropic, tag=ProxyRules-Anthropic, enabled=true
https://raw.githubusercontent.com/yupaiLy/ProxyRules/main/Rules/GoogleAI.list, policy=Google AI, tag=ProxyRules-GoogleAI, enabled=true
https://raw.githubusercontent.com/yupaiLy/ProxyRules/main/Rules/OverseasAI.list, policy=海外 AI, tag=ProxyRules-OverseasAI, enabled=true
```

### Surge

添加到现有的 `[Rule]` 段。示例每 6 小时检查一次更新。

```ini
RULE-SET,https://raw.githubusercontent.com/yupaiLy/ProxyRules/main/Rules/Direct.list,DIRECT,update-interval=21600
RULE-SET,https://raw.githubusercontent.com/yupaiLy/ProxyRules/main/Rules/OpenAI.list,OpenAI,update-interval=21600
RULE-SET,https://raw.githubusercontent.com/yupaiLy/ProxyRules/main/Rules/Anthropic.list,Anthropic,update-interval=21600
RULE-SET,https://raw.githubusercontent.com/yupaiLy/ProxyRules/main/Rules/GoogleAI.list,"Google AI",update-interval=21600
RULE-SET,https://raw.githubusercontent.com/yupaiLy/ProxyRules/main/Rules/OverseasAI.list,"海外 AI",update-interval=21600
```

## 维护

在 `Rules/` 下选择目标列表，每行只写匹配类型和域名。精确匹配使用 `DOMAIN,api.example.com`，同时匹配根域名与子域名使用 `DOMAIN-SUFFIX,example.org`。

提交前运行 `python3 scripts/validate.py`。脚本会检查格式、重复项、跨列表冲突、后缀覆盖、部分本地地址及常见凭据特征。GitHub Actions 在推送和拉取请求时复查。请在提交前人工确认每个域名都适合公开。

客户端订阅 main 分支，按各自的刷新周期拉取。需要立即生效时，在客户端更新远程规则。回滚时还原相关提交，再刷新两端订阅。
