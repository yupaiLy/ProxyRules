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

[策略图标与来源](Icons/README.md) · [公开配置模板](Configs/README.md)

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

## 上游订阅

[![定时同步](https://github.com/yupaiLy/ProxyRules/actions/workflows/sync.yml/badge.svg)](https://github.com/yupaiLy/ProxyRules/actions/workflows/sync.yml)

GitHub Actions 计划每 6 小时检查一次，也可以手动运行。下载失败、格式异常、规则数量骤变或测试失败时，工作流会停止发布。有效规则有变化时才提交。上方 5 份自定义列表优先，保留各设备的本地特例。

以下示例按匹配顺序排列，可添加到个人规则之后。Surge 的 Ads 使用广告拦截，Telegram 和 TelegramIP 使用 Telegram，Streaming 和 OtherMedia 使用流媒体，LocalMedia、China 和 AppleCN 使用全球直连，Services 和 Proxy 使用节点选择。Loon 的 Ads 使用广告拦截，Telegram 和 TelegramIP 使用 Telegram，Streaming 使用流媒体，Proxy 使用节点选择，LocalServices 使用 DIRECT，包含网易云音乐和 Microsoft。Loon 的国内及地区专用规则继续按本地设置使用。


<details>
<summary>Surge 订阅配置</summary>

```ini
RULE-SET,https://raw.githubusercontent.com/yupaiLy/ProxyRules/main/Dist/Surge/Ads.list,广告拦截,update-interval=21600,no-resolve
RULE-SET,https://raw.githubusercontent.com/yupaiLy/ProxyRules/main/Dist/Surge/Telegram.list,Telegram,update-interval=21600,no-resolve
RULE-SET,https://raw.githubusercontent.com/yupaiLy/ProxyRules/main/Dist/Surge/TelegramIP.list,Telegram,update-interval=21600,no-resolve
RULE-SET,https://raw.githubusercontent.com/yupaiLy/ProxyRules/main/Dist/Surge/Streaming.list,流媒体,update-interval=21600,no-resolve
RULE-SET,https://raw.githubusercontent.com/yupaiLy/ProxyRules/main/Dist/Surge/LocalMedia.list,全球直连,update-interval=21600,no-resolve
RULE-SET,https://raw.githubusercontent.com/yupaiLy/ProxyRules/main/Dist/Surge/Services.list,节点选择,update-interval=21600,no-resolve
RULE-SET,https://raw.githubusercontent.com/yupaiLy/ProxyRules/main/Dist/Surge/China.list,全球直连,update-interval=21600,no-resolve
RULE-SET,https://raw.githubusercontent.com/yupaiLy/ProxyRules/main/Dist/Surge/AppleCN.list,全球直连,update-interval=21600,no-resolve
RULE-SET,https://raw.githubusercontent.com/yupaiLy/ProxyRules/main/Dist/Surge/Proxy.list,节点选择,update-interval=21600,no-resolve
RULE-SET,https://raw.githubusercontent.com/yupaiLy/ProxyRules/main/Dist/Surge/OtherMedia.list,流媒体,update-interval=21600,no-resolve
```

</details>

<details>
<summary>Loon 订阅配置</summary>

```ini
https://raw.githubusercontent.com/yupaiLy/ProxyRules/main/Dist/Loon/Ads.list, policy=广告拦截, tag=PR-Ads, enabled=true
https://raw.githubusercontent.com/yupaiLy/ProxyRules/main/Dist/Loon/Telegram.list, policy=Telegram, tag=PR-Telegram, enabled=true
https://raw.githubusercontent.com/yupaiLy/ProxyRules/main/Dist/Loon/TelegramIP.list, policy=Telegram, tag=PR-TelegramIP, enabled=true
https://raw.githubusercontent.com/yupaiLy/ProxyRules/main/Dist/Loon/Streaming.list, policy=流媒体, tag=PR-Streaming, enabled=true
https://raw.githubusercontent.com/yupaiLy/ProxyRules/main/Dist/Loon/LocalServices.list, policy=DIRECT, tag=PR-LocalServices, enabled=true
https://raw.githubusercontent.com/yupaiLy/ProxyRules/main/Dist/Loon/Proxy.list, policy=节点选择, tag=PR-Proxy, enabled=true
```

</details>

<!-- sync:start -->
最近一次检查为 2026-12-26 15:27 北京时间。
最近一次内容更新为 2026-12-25 18:56 北京时间，共跟踪 36 个源文件。

| 客户端 | 订阅 | 规则数 |
| --- | --- | ---: |
| Surge | [Ads](Dist/Surge/Ads.list) | 1596 |
| Surge | [Telegram](Dist/Surge/Telegram.list) | 28 |
| Surge | [TelegramIP](Dist/Surge/TelegramIP.list) | 9 |
| Surge | [Streaming](Dist/Surge/Streaming.list) | 242 |
| Surge | [LocalMedia](Dist/Surge/LocalMedia.list) | 54 |
| Surge | [Services](Dist/Surge/Services.list) | 94 |
| Surge | [China](Dist/Surge/China.list) | 932 |
| Surge | [AppleCN](Dist/Surge/AppleCN.list) | 9 |
| Surge | [Proxy](Dist/Surge/Proxy.list) | 7131 |
| Surge | [OtherMedia](Dist/Surge/OtherMedia.list) | 192 |
| Loon | [Ads](Dist/Loon/Ads.list) | 1596 |
| Loon | [Telegram](Dist/Loon/Telegram.list) | 28 |
| Loon | [TelegramIP](Dist/Loon/TelegramIP.list) | 9 |
| Loon | [Streaming](Dist/Loon/Streaming.list) | 473 |
| Loon | [LocalServices](Dist/Loon/LocalServices.list) | 481 |
| Loon | [Proxy](Dist/Loon/Proxy.list) | 7416 |

| 上游文件 | 许可 |
| --- | --- |
| [ACL4SSR / BanAD](https://raw.githubusercontent.com/ACL4SSR/ACL4SSR/master/Clash/BanAD.list) | [CC-BY-SA-4.0](LICENSES/ACL4SSR.txt) |
| [ACL4SSR / BanProgramAD](https://raw.githubusercontent.com/ACL4SSR/ACL4SSR/master/Clash/BanProgramAD.list) | [CC-BY-SA-4.0](LICENSES/ACL4SSR.txt) |
| [ACL4SSR / Telegram](https://raw.githubusercontent.com/ACL4SSR/ACL4SSR/master/Clash/Telegram.list) | [CC-BY-SA-4.0](LICENSES/ACL4SSR.txt) |
| [ACL4SSR / YouTube](https://raw.githubusercontent.com/ACL4SSR/ACL4SSR/master/Clash/Ruleset/YouTube.list) | [CC-BY-SA-4.0](LICENSES/ACL4SSR.txt) |
| [ACL4SSR / Netflix](https://raw.githubusercontent.com/ACL4SSR/ACL4SSR/master/Clash/Ruleset/Netflix.list) | [CC-BY-SA-4.0](LICENSES/ACL4SSR.txt) |
| [ACL4SSR / BilibiliHMT](https://raw.githubusercontent.com/ACL4SSR/ACL4SSR/master/Clash/Ruleset/BilibiliHMT.list) | [CC-BY-SA-4.0](LICENSES/ACL4SSR.txt) |
| [ACL4SSR / Bilibili](https://raw.githubusercontent.com/ACL4SSR/ACL4SSR/master/Clash/Ruleset/Bilibili.list) | [CC-BY-SA-4.0](LICENSES/ACL4SSR.txt) |
| [ACL4SSR / NetEaseMusic](https://raw.githubusercontent.com/ACL4SSR/ACL4SSR/master/Clash/Ruleset/NetEaseMusic.list) | [CC-BY-SA-4.0](LICENSES/ACL4SSR.txt) |
| [ACL4SSR / GoogleFCM](https://raw.githubusercontent.com/ACL4SSR/ACL4SSR/master/Clash/Ruleset/GoogleFCM.list) | [CC-BY-SA-4.0](LICENSES/ACL4SSR.txt) |
| [ACL4SSR / Epic](https://raw.githubusercontent.com/ACL4SSR/ACL4SSR/master/Clash/Ruleset/Epic.list) | [CC-BY-SA-4.0](LICENSES/ACL4SSR.txt) |
| [ACL4SSR / Origin](https://raw.githubusercontent.com/ACL4SSR/ACL4SSR/master/Clash/Ruleset/Origin.list) | [CC-BY-SA-4.0](LICENSES/ACL4SSR.txt) |
| [ACL4SSR / Sony](https://raw.githubusercontent.com/ACL4SSR/ACL4SSR/master/Clash/Ruleset/Sony.list) | [CC-BY-SA-4.0](LICENSES/ACL4SSR.txt) |
| [ACL4SSR / Steam](https://raw.githubusercontent.com/ACL4SSR/ACL4SSR/master/Clash/Ruleset/Steam.list) | [CC-BY-SA-4.0](LICENSES/ACL4SSR.txt) |
| [ACL4SSR / Nintendo](https://raw.githubusercontent.com/ACL4SSR/ACL4SSR/master/Clash/Ruleset/Nintendo.list) | [CC-BY-SA-4.0](LICENSES/ACL4SSR.txt) |
| [ACL4SSR / LocalAreaNetwork](https://raw.githubusercontent.com/ACL4SSR/ACL4SSR/master/Clash/LocalAreaNetwork.list) | [CC-BY-SA-4.0](LICENSES/ACL4SSR.txt) |
| [ACL4SSR / UnBan](https://raw.githubusercontent.com/ACL4SSR/ACL4SSR/master/Clash/UnBan.list) | [CC-BY-SA-4.0](LICENSES/ACL4SSR.txt) |
| [ACL4SSR / GoogleCN](https://raw.githubusercontent.com/ACL4SSR/ACL4SSR/master/Clash/GoogleCN.list) | [CC-BY-SA-4.0](LICENSES/ACL4SSR.txt) |
| [ACL4SSR / SteamCN](https://raw.githubusercontent.com/ACL4SSR/ACL4SSR/master/Clash/Ruleset/SteamCN.list) | [CC-BY-SA-4.0](LICENSES/ACL4SSR.txt) |
| [ACL4SSR / ChinaMedia](https://raw.githubusercontent.com/ACL4SSR/ACL4SSR/master/Clash/ChinaMedia.list) | [CC-BY-SA-4.0](LICENSES/ACL4SSR.txt) |
| [ACL4SSR / ChinaDomain](https://raw.githubusercontent.com/ACL4SSR/ACL4SSR/master/Clash/ChinaDomain.list) | [CC-BY-SA-4.0](LICENSES/ACL4SSR.txt) |
| [ACL4SSR / ChinaCompanyIp](https://raw.githubusercontent.com/ACL4SSR/ACL4SSR/master/Clash/ChinaCompanyIp.list) | [CC-BY-SA-4.0](LICENSES/ACL4SSR.txt) |
| [ACL4SSR / ProxyGFWlist](https://raw.githubusercontent.com/ACL4SSR/ACL4SSR/master/Clash/ProxyGFWlist.list) | [CC-BY-SA-4.0](LICENSES/ACL4SSR.txt) |
| [ACL4SSR / ProxyMedia](https://raw.githubusercontent.com/ACL4SSR/ACL4SSR/master/Clash/ProxyMedia.list) | [CC-BY-SA-4.0](LICENSES/ACL4SSR.txt) |
| [ACL4SSR / Microsoft](https://raw.githubusercontent.com/ACL4SSR/ACL4SSR/master/Clash/Ruleset/Microsoft.list) | [CC-BY-SA-4.0](LICENSES/ACL4SSR.txt) |
| [Sukka / AppleCN](https://ruleset.skk.moe/List/non_ip/apple_cn.conf) | [AGPL-3.0](LICENSES/Sukka.txt) |
| [V2Fly / V2Youtube](https://raw.githubusercontent.com/v2fly/domain-list-community/master/data/youtube) | [MIT](LICENSES/V2Fly.txt) |
| [V2Fly / V2Google](https://raw.githubusercontent.com/v2fly/domain-list-community/master/data/google) | [MIT](LICENSES/V2Fly.txt) |
| [V2Fly / V2Telegram](https://raw.githubusercontent.com/v2fly/domain-list-community/master/data/telegram) | [MIT](LICENSES/V2Fly.txt) |
| [V2Fly / V2Microsoft](https://raw.githubusercontent.com/v2fly/domain-list-community/master/data/microsoft) | [MIT](LICENSES/V2Fly.txt) |
| [V2Fly / V2Bing](https://raw.githubusercontent.com/v2fly/domain-list-community/master/data/bing) | [MIT](LICENSES/V2Fly.txt) |
| [V2Fly / V2Onedrive](https://raw.githubusercontent.com/v2fly/domain-list-community/master/data/onedrive) | [MIT](LICENSES/V2Fly.txt) |
| [V2Fly / V2MicrosoftPki](https://raw.githubusercontent.com/v2fly/domain-list-community/master/data/microsoft-pki) | [MIT](LICENSES/V2Fly.txt) |
| [V2Fly / V2Msn](https://raw.githubusercontent.com/v2fly/domain-list-community/master/data/msn) | [MIT](LICENSES/V2Fly.txt) |
| [V2Fly / V2GooglePlay](https://raw.githubusercontent.com/v2fly/domain-list-community/master/data/google-play) | [MIT](LICENSES/V2Fly.txt) |
| [V2Fly / V2GoogleTrustServices](https://raw.githubusercontent.com/v2fly/domain-list-community/master/data/google-trust-services) | [MIT](LICENSES/V2Fly.txt) |
| [Sukka / TelegramIP](https://ruleset.skk.moe/List/ip/telegram.conf) | [AGPL-3.0](LICENSES/Sukka.txt) |
<!-- sync:end -->

## 同步维护

源地址见 [sources.json](sources.json)。[上游许可、修改说明及源代码](LICENSES/README.md) 随仓库提供。Upstream 存放来源快照，Dist 按客户端排序并去重。V2Fly 只取所选文件直接列出的域名，跳过嵌套引用、广告和遥测标签。Loon 成品排除进程及 URL 正则。自定义域名优先匹配，跨列表的相同条目以先出现的列表为准。

本地运行 `python3 scripts/sync.py` 刷新上游。修改自定义列表后可执行 `python3 scripts/sync.py --offline` 重新生成成品，再运行 `python3 scripts/validate.py` 和 `python3 scripts/build.py` 复核。提交时将变更的生成文件一起提交。
