# 公开配置模板

| 文件 | 内容 |
| --- | --- |
| [Loon-public.lcf](Loon-public.lcf) | 当前 Loon 的 DNS、策略组、规则和远程规则订阅 |
| [Surge-public.conf](Surge-public.conf) | 当前 Surge 的 DNS、策略组、规则和 Host 映射 |

## 导入前设置节点订阅

两份模板都只需要替换一个地址。

https://example.com/replace-with-your-node-subscription

将它换成自己的机场订阅地址后再导入配置。Loon 会通过 [Remote Proxy] 生成节点，Surge 会通过「手动切换」策略组的 policy-path 生成节点。地区节点、智能选择、AI 策略组和服务策略组会根据这些节点自动工作。

规则订阅、策略图标、测速地址和刷新周期已经写好，软件导入后会按配置加载。节点订阅地址属于个人凭据，需要自己填写。

这两份文件只保留分流相关内容。节点列表、机场订阅地址、订阅凭据、MITM 证书与密码、Tailscale 密钥、本地 API、插件和脚本均已移除。策略组保留当前名称和排序。

文件中的规则地址指向本仓库和公开上游，方便查看当前分流结构。GitHub Actions 会检查文件中没有注释、私有地址、证书、密码和额外订阅凭据。

