# ProxyRules

[![规则校验](https://github.com/yupaiLy/ProxyRules/actions/workflows/validate.yml/badge.svg)](https://github.com/yupaiLy/ProxyRules/actions/workflows/validate.yml)

Loon 和 Surge 按相同顺序订阅同一套规则。[公开模板与导入方法](Configs/README.md)已配置好规则地址，导入前只需填写自己的节点订阅。个人直连和 AI 规则优先匹配。

| 规则 | 策略 | 覆盖范围 |
| --- | --- | --- |
| [Direct](Rules/Direct.list) | DIRECT | 国内 AI、常用国内服务及验证码 |
| [OpenAI](Rules/OpenAI.list) | OpenAI | ChatGPT、Codex、API 与静态资源 |
| [Anthropic](Rules/Anthropic.list) | Anthropic | Claude、Claude Code 与 API |
| [GoogleAI](Rules/GoogleAI.list) | Google AI | Gemini、AI Studio、NotebookLM 等 |
| [OverseasAI](Rules/OverseasAI.list) | 海外 AI | Copilot、Cursor、Grok、Perplexity 等 |

[策略图标与来源](Icons/README.md)

## 接入

已有配置可按下方顺序添加订阅。策略组名称需与客户端一致，旧版 Dist/Loon 和 Dist/Surge 地址继续供已导入的配置使用。迁移时先确认新规则下载成功，再停用旧订阅。

两端优先匹配自定义直连与 AI，再匹配广告、Telegram、流媒体、国内服务、微软与 Apple。国内域名表覆盖常用网站及图片、下载等子域名。通用代理规则之后用 IP、ASN 和 GEOIP 判断国内地址，其余流量交给「漏网之鱼」。客户端本地规则、插件和网络模式也会影响实际结果。

<details>
<summary>Loon · [Remote Rule]</summary>

```ini
https://raw.githubusercontent.com/yupaiLy/ProxyRules/main/Rules/Direct.list, policy=DIRECT, tag=ProxyRules-Direct, enabled=true
https://raw.githubusercontent.com/yupaiLy/ProxyRules/main/Rules/OpenAI.list, policy=OpenAI, tag=ProxyRules-OpenAI, enabled=true
https://raw.githubusercontent.com/yupaiLy/ProxyRules/main/Rules/Anthropic.list, policy=Anthropic, tag=ProxyRules-Anthropic, enabled=true
https://raw.githubusercontent.com/yupaiLy/ProxyRules/main/Rules/GoogleAI.list, policy=Google AI, tag=ProxyRules-GoogleAI, enabled=true
https://raw.githubusercontent.com/yupaiLy/ProxyRules/main/Rules/OverseasAI.list, policy=海外 AI, tag=ProxyRules-OverseasAI, enabled=true
https://raw.githubusercontent.com/yupaiLy/ProxyRules/main/Dist/Shared/Ads.list, policy=广告拦截, tag=PR-Ads, enabled=true
https://raw.githubusercontent.com/yupaiLy/ProxyRules/main/Dist/Shared/Telegram.list, policy=Telegram, tag=PR-Telegram, enabled=true
https://raw.githubusercontent.com/yupaiLy/ProxyRules/main/Dist/Shared/TelegramIP.list, policy=Telegram, tag=PR-TelegramIP, enabled=true
https://raw.githubusercontent.com/yupaiLy/ProxyRules/main/Dist/Shared/Streaming.list, policy=流媒体, tag=PR-Streaming, enabled=true
https://raw.githubusercontent.com/yupaiLy/ProxyRules/main/Dist/Shared/LocalServices.list, policy=DIRECT, tag=PR-LocalServices, enabled=true
https://raw.githubusercontent.com/yupaiLy/ProxyRules/main/Dist/Shared/AppleCN.list, policy=DIRECT, tag=PR-AppleCN, enabled=true
https://raw.githubusercontent.com/yupaiLy/ProxyRules/main/Dist/Shared/Apple.list, policy=DIRECT, tag=PR-Apple, enabled=true
https://raw.githubusercontent.com/yupaiLy/ProxyRules/main/Dist/Shared/Services.list, policy=节点选择, tag=PR-Services, enabled=true
https://raw.githubusercontent.com/yupaiLy/ProxyRules/main/Dist/Shared/China.list, policy=DIRECT, tag=PR-China, enabled=true
https://raw.githubusercontent.com/yupaiLy/ProxyRules/main/Dist/Shared/ChinaDomains.list, policy=DIRECT, tag=PR-ChinaDomains, enabled=true
https://raw.githubusercontent.com/yupaiLy/ProxyRules/main/Dist/Shared/Proxy.list, policy=节点选择, tag=PR-Proxy, enabled=true
https://raw.githubusercontent.com/yupaiLy/ProxyRules/main/Dist/Shared/Speedtest.list, policy=自动选择, tag=PR-Speedtest, enabled=true
https://raw.githubusercontent.com/yupaiLy/ProxyRules/main/Dist/Shared/ChinaIP.list, policy=DIRECT, tag=PR-ChinaIP, enabled=true
https://raw.githubusercontent.com/yupaiLy/ProxyRules/main/Dist/Shared/ChinaASN.list, policy=DIRECT, tag=PR-ChinaASN, enabled=true
```

在 [Rule] 中把 `GEOIP,CN,DIRECT` 放在 `FINAL,漏网之鱼` 前。

</details>

<details>
<summary>Surge · [Rule]</summary>

```ini
RULE-SET,https://raw.githubusercontent.com/yupaiLy/ProxyRules/main/Rules/Direct.list,DIRECT,update-interval=21600
RULE-SET,https://raw.githubusercontent.com/yupaiLy/ProxyRules/main/Rules/OpenAI.list,OpenAI,update-interval=21600
RULE-SET,https://raw.githubusercontent.com/yupaiLy/ProxyRules/main/Rules/Anthropic.list,Anthropic,update-interval=21600
RULE-SET,https://raw.githubusercontent.com/yupaiLy/ProxyRules/main/Rules/GoogleAI.list,"Google AI",update-interval=21600
RULE-SET,https://raw.githubusercontent.com/yupaiLy/ProxyRules/main/Rules/OverseasAI.list,"海外 AI",update-interval=21600
RULE-SET,https://raw.githubusercontent.com/yupaiLy/ProxyRules/main/Dist/Shared/Ads.list,广告拦截,update-interval=21600,no-resolve
RULE-SET,https://raw.githubusercontent.com/yupaiLy/ProxyRules/main/Dist/Shared/Telegram.list,Telegram,update-interval=21600,no-resolve
RULE-SET,https://raw.githubusercontent.com/yupaiLy/ProxyRules/main/Dist/Shared/TelegramIP.list,Telegram,update-interval=21600,no-resolve
RULE-SET,https://raw.githubusercontent.com/yupaiLy/ProxyRules/main/Dist/Shared/Streaming.list,流媒体,update-interval=21600,no-resolve
RULE-SET,https://raw.githubusercontent.com/yupaiLy/ProxyRules/main/Dist/Shared/LocalServices.list,DIRECT,update-interval=21600,no-resolve
RULE-SET,https://raw.githubusercontent.com/yupaiLy/ProxyRules/main/Dist/Shared/AppleCN.list,DIRECT,update-interval=21600,no-resolve
RULE-SET,https://raw.githubusercontent.com/yupaiLy/ProxyRules/main/Dist/Shared/Apple.list,DIRECT,update-interval=21600,no-resolve
RULE-SET,https://raw.githubusercontent.com/yupaiLy/ProxyRules/main/Dist/Shared/Services.list,节点选择,update-interval=21600,no-resolve
RULE-SET,https://raw.githubusercontent.com/yupaiLy/ProxyRules/main/Dist/Shared/China.list,DIRECT,update-interval=21600,no-resolve
RULE-SET,https://raw.githubusercontent.com/yupaiLy/ProxyRules/main/Dist/Shared/ChinaDomains.list,DIRECT,update-interval=21600,no-resolve
RULE-SET,https://raw.githubusercontent.com/yupaiLy/ProxyRules/main/Dist/Shared/Proxy.list,节点选择,update-interval=21600,no-resolve
RULE-SET,https://raw.githubusercontent.com/yupaiLy/ProxyRules/main/Dist/Shared/Speedtest.list,自动选择,update-interval=21600,no-resolve
RULE-SET,https://raw.githubusercontent.com/yupaiLy/ProxyRules/main/Dist/Shared/ChinaIP.list,DIRECT,update-interval=21600,no-resolve
RULE-SET,https://raw.githubusercontent.com/yupaiLy/ProxyRules/main/Dist/Shared/ChinaASN.list,DIRECT,update-interval=21600,no-resolve
GEOIP,CN,DIRECT
FINAL,漏网之鱼,dns-failed
```

</details>

## 维护

在 `Rules/` 下选择目标列表，每行只写匹配类型和域名。精确匹配使用 `DOMAIN,api.example.com`，同时匹配根域名与子域名使用 `DOMAIN-SUFFIX,example.org`。

提交前运行 `python3 scripts/validate.py`。脚本会检查格式、重复项、跨列表冲突、后缀覆盖、部分本地地址及常见凭据特征。GitHub Actions 在推送和拉取请求时复查。请在提交前人工确认每个域名都适合公开。

客户端订阅 main 分支，按各自的刷新周期拉取。需要立即生效时，在客户端更新远程规则。回滚时还原相关提交，再刷新两端订阅。

## 上游订阅

[![定时同步](https://github.com/yupaiLy/ProxyRules/actions/workflows/sync.yml/badge.svg)](https://github.com/yupaiLy/ProxyRules/actions/workflows/sync.yml)

GitHub Actions 计划每 6 小时检查一次，也可以手动运行。下载失败、格式异常、规则数量骤变或测试失败时，工作流会停止发布。每次成功检查都会更新北京时间。规则变化时一同提交快照和生成文件。两份模板的地址、策略、顺序以及国内和海外域名样本都会在发布前校验。

<!-- sync:start -->
最近一次检查为 2027-01-01 04:37 北京时间。
最近一次内容更新为 2026-12-31 16:05 北京时间，共跟踪 44 个源文件。

| 客户端 | 订阅 | 规则数 |
| --- | --- | ---: |
| Loon 和 Surge | [Ads](Dist/Shared/Ads.list) | 1596 |
| Loon 和 Surge | [Telegram](Dist/Shared/Telegram.list) | 29 |
| Loon 和 Surge | [TelegramIP](Dist/Shared/TelegramIP.list) | 9 |
| Loon 和 Surge | [Streaming](Dist/Shared/Streaming.list) | 520 |
| Loon 和 Surge | [LocalServices](Dist/Shared/LocalServices.list) | 501 |
| Loon 和 Surge | [AppleCN](Dist/Shared/AppleCN.list) | 9 |
| Loon 和 Surge | [Apple](Dist/Shared/Apple.list) | 919 |
| Loon 和 Surge | [Services](Dist/Shared/Services.list) | 94 |
| Loon 和 Surge | [China](Dist/Shared/China.list) | 929 |
| Loon 和 Surge | [ChinaDomains](Dist/Shared/ChinaDomains.list) | 107772 |
| Loon 和 Surge | [Proxy](Dist/Shared/Proxy.list) | 7337 |
| Loon 和 Surge | [Speedtest](Dist/Shared/Speedtest.list) | 3623 |
| Loon 和 Surge | [ChinaIP](Dist/Shared/ChinaIP.list) | 5362 |
| Loon 和 Surge | [ChinaASN](Dist/Shared/ChinaASN.list) | 5231 |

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
| [Loyalsoldier / ChinaDirect](https://raw.githubusercontent.com/Loyalsoldier/surge-rules/release/ruleset/direct.txt) | [GPL-3.0](LICENSES/Loyalsoldier.txt) |
| [Loyalsoldier / ChinaCIDR](https://raw.githubusercontent.com/Loyalsoldier/surge-rules/release/ruleset/cncidr.txt) | [GPL-3.0](LICENSES/Loyalsoldier.txt) |
| [ASN-China / ChinaASN](https://raw.githubusercontent.com/missuo/ASN-China/main/ASN.China.list) | [MIT](LICENSES/ASN-China.txt) |
| [ACL4SSR / Apple](https://raw.githubusercontent.com/ACL4SSR/ACL4SSR/master/Clash/Apple.list) | [CC-BY-SA-4.0](LICENSES/ACL4SSR.txt) |
| [V2Fly / V2Apple](https://raw.githubusercontent.com/v2fly/domain-list-community/master/data/apple) | [MIT](LICENSES/V2Fly.txt) |
| [V2Fly / V2iCloud](https://raw.githubusercontent.com/v2fly/domain-list-community/master/data/icloud) | [MIT](LICENSES/V2Fly.txt) |
| [V2Fly / V2TikTok](https://raw.githubusercontent.com/v2fly/domain-list-community/master/data/tiktok) | [MIT](LICENSES/V2Fly.txt) |
| [Sukka / Speedtest](https://ruleset.skk.moe/List/domainset/speedtest.conf) | [AGPL-3.0](LICENSES/Sukka.txt) |
<!-- sync:end -->

## 同步维护

源地址见 [sources.json](sources.json)。[上游许可、修改说明及源代码](LICENSES/README.md) 随仓库提供。Upstream 存放来源快照，Dist/Shared 按两端共同的匹配顺序去重。V2Fly 只取所选文件直接列出的域名，跳过嵌套引用、广告和遥测标签。两端共用的成品排除进程及 URL 正则。自定义域名优先匹配，跨列表的相同条目以先出现的列表为准。

本地运行 `python3 scripts/sync.py` 刷新上游。修改自定义列表后可执行 `python3 scripts/sync.py --offline` 重新生成成品，再运行 `python3 scripts/validate.py` 和 `python3 scripts/build.py` 复核。提交时将变更的生成文件一起提交。
