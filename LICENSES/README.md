# 规则来源与许可

各上游保留原有权利，详细文件地址见 [sources.json](../sources.json)。[Upstream](../Upstream) 保存公开文本快照，统一换行和 UTF-8 编码。最近的生成时间见[首页](../README.md)，每次变更的差异与日期可在 Git 历史中查阅。

| 上游 | 快照与许可 | 处理方式 |
| --- | --- | --- |
| [ACL4SSR](https://github.com/ACL4SSR/ACL4SSR) | [快照](../Upstream/ACL4SSR) · [CC BY-SA 4.0](ACL4SSR.txt) | 选取、合并、去重、规范网段及按客户端过滤。含这些规则的成品按 CC BY-SA 4.0 共享，须保留署名和修改说明。 |
| [V2Fly domain-list-community](https://github.com/v2fly/domain-list-community) | [快照](../Upstream/V2Fly) · [MIT](V2Fly.txt) | Copyright © 2018–2019 V2Ray。选入明确的域名和完整主机名，保留 MIT 声明，部分成品与 ACL4SSR 数据合并。 |
| [SukkaW/Surge](https://github.com/SukkaW/Surge) | [快照](../Upstream/Sukka) · [AGPL 3.0](Sukka.txt) | AppleCN、TelegramIP 和 Speedtest 单独输出，保留 AGPL 3.0。原始生成项目见上游源码，本站的修改为格式化、去重和过滤。 |
| [Loyalsoldier/surge-rules](https://github.com/Loyalsoldier/surge-rules) | [快照](../Upstream/Loyalsoldier) · [GPL 3.0](Loyalsoldier.txt) | direct.txt 和 cncidr.txt 分别生成 ChinaDomains 和 ChinaIP，规范网段、过滤和去重。 |
| [missuo/ASN-China](https://github.com/missuo/ASN-China) | [快照](../Upstream/ASN-China) · [MIT](ASN-China.txt) | Copyright © 2022 Vincent Young。提取自治系统编号，生成 IP-ASN 规则并添加 no-resolve。 |

生成对应版本所需的快照、[同步脚本](../scripts/sync.py)、[转换脚本](../scripts/build.py) 和校验脚本均可在同一提交中取得。在仓库根目录使用 Python 3.11 或更新版本运行 `python3 scripts/sync.py --offline`。各上游没有为本项目背书。图标来源及授权另见[图标目录](../Icons/README.md)。
