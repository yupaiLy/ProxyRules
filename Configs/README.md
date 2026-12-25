# 公开配置模板

| 文件 | 内容 |
| --- | --- |
| [Loon-public.lcf](Loon-public.lcf) | 当前 Loon 的 DNS、策略组、规则和远程规则订阅 |
| [Surge-public.conf](Surge-public.conf) | 当前 Surge 的 DNS、策略组、规则和 Host 映射 |

这两份文件只保留分流相关内容。节点列表、机场订阅地址、订阅凭据、MITM 证书与密码、Tailscale 密钥、本地 API、插件和脚本均已移除。策略组保留当前名称和排序，节点来源需要在本地配置。

文件中的规则地址指向本仓库和公开上游，方便查看当前分流结构。GitHub Actions 会检查文件中没有注释、私有地址、证书、密码和订阅凭据。

