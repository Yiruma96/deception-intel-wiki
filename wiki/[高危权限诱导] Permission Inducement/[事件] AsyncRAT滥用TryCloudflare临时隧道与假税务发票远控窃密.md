# [事件] AsyncRAT 滥用 TryCloudflare 临时隧道与假税务发票远控窃密

* **攻击类型**：高危权限诱导
* **活跃时间与地区**：2024–2025 · 美国、加拿大、巴西及英/法/西/德语区企业办公终端
* **涉事软件与样本**：`AsyncRAT`（TryCloudflare 随机子域 WebDAV `.URL`/`.LNK`/`.VBS` 链、`Storm-1607` `reports_528647.html` 及 `MintsLoader`）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 在报税季群发以发票、税务申报、包裹递送或 Booking.com 异常为主题的商务钓鱼邮件，伪造知名财会软件发件人头部。 | **【伪造 QuickBooks 发件人头部】**<br>发件人头：「Intuit QuickBooks <work@secure.net>」 |
| **2. 诱导进入/下载** | 诱骗用户双击附件中的 `.URL` 网络快捷方式或 HTML 发票，通过 `*.trycloudflare.com` 临时免费隧道从 WebDAV 远程加载 `.LNK`/`.VBS` 脚本。 | — |
| **3. 端内强迫交互** | 后台拉取运行环境与混淆脚本的同时，前台刻意弹出正常 PDF 诱饵文档掩盖异常执行痕迹。 | — |
| **4. 盗刷/收割** | 植入 `AsyncRAT` 建立持久化远控通道，实施键盘记录、凭据窃取与二次载荷投递。 | — |

### 汇聚信源与样本
* [Proofpoint: Threat Actor Abuses Cloudflare Tunnels to Deliver AsyncRAT & XWorm (2024)](https://www.proofpoint.com/us/blog/threat-insight/threat-actor-abuses-cloudflare-tunnels-deliver-rats)
* [Proofpoint: Security Brief — Threat Actors Take Taxes Into Account (2025-01)](https://www.proofpoint.com/us/blog/threat-insight/security-brief-threat-actors-take-taxes-account)

### 实测在野样本逆向剖析（直接挂载）
