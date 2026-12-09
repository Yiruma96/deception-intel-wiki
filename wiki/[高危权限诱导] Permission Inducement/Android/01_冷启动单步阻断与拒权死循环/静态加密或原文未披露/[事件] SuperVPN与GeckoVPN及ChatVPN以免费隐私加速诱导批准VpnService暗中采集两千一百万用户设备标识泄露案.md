# [事件] SuperVPN与GeckoVPN及ChatVPN以免费隐私加速诱导批准VpnService暗中采集两千一百万用户设备标识泄露案

* **攻击类型**：高危权限诱导 · 免费隐私/VPN 应用超范围信息采集与服务端配置缺陷致大规模数据泄露
* **活跃时间与地区**：2021 年 2 月 24 日数据库被脱库，2021 年 3 月公开披露（此前 2020 年 7 月 VPNMentor 曾披露含 SuperVPN 在内的多家 VPN 泄露 1.2TB 日志） · 全球多国 Android 用户 · 波及 2100 万（21 million）名用户；披露时三款应用在 Google Play 累计下载量分别为 SuperVPN 逾 1 亿次、GeckoVPN 逾 100 万次、ChatVPN 逾 5 万次
* **涉事软件与样本**：三款免费 Android VPN 应用 `SuperVPN`、`GeckoVPN`、`ChatVPN`（黑客论坛截图中露出 Google Play 应用链接后缀 `...vpnpayment`、`...pervpnfree`、`...onet.gecko`、`...h2.chatvpn`）；泄露数据库文件名为 `vpn_users_google`、`vpn_binddevice`、`chatvpn_users`；泄露字段涵盖电子邮箱、密码（前两款为哈希值，ChatVPN 为明文）、用户全名、国家、支付信息及设备序列号与设备 ID（未泄露用户 IP 地址）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：借免费 VPN 服务在应用商店大规模获客

* **行为序列与强迫交互**：
  1. 涉事三款免费 Android VPN 应用（`SuperVPN`、`GeckoVPN`、`ChatVPN`）长期上架 Google Play，面向追求网络访问与安全连接的移动端用户广泛分发，累计获取超一亿次安装。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：应用注册使用与后台广泛留存敏感数据

* **行为序列与强迫交互**：
  1. 用户安装并注册使用上述免费 VPN 服务后，服务端并未严格贯彻最小化留存原则，而是在后台集中采集并存储用户全名、电子邮箱、登录凭据（其中 ChatVPN 以明文保存密码）、所在国家及支付账单记录。
  2. 其中至少一个关联数据库（`vpn_binddevice`）还额外绑定记录了用户的终端硬件序列号与设备唯一标识（device serial numbers and IDs）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：服务端默认弱口令配置失误遭外部脱库

* **行为序列与强迫交互**：
  1. 涉事 VPN 运营方服务器存在严重安全配置失误，保留了默认用户名与默认密码访问入口。
  2. 攻击者利用该默认凭据漏洞直接接入后端数据库，于 2021 年 2 月 24 日导出总计 2100 万名用户的三个数据库记录（`vpn_users_google`、`vpn_binddevice`、`chatvpn_users`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：黑客论坛公开兜售全量用户与设备指纹库

* **行为序列与强迫交互**：
  1. 攻击者（ID `000`）在知名黑客论坛发帖公开兜售上述三款免费 VPN 应用的 2100 万条用户与设备数据，贴出对应 Google Play 应用链接及 Ghostbin 样本链接，并引导意向买家通过 Telegram 私信购取（后续经 CyberNews 披露并获 Have I Been Pwned? 确认）。
* **真实诱骗原话 / 界面文案**：

> **【黑客论坛数据兜售帖原话（来源：报告原图）】**
> * 帖文标题：`"SELLING GeckoVPN SuperVPN ChatVPN 21m"`（出售 GeckoVPN、SuperVPN、ChatVPN 2100 万条数据）
> * 正文说明：`"Selling the data of 3 vpn services one being the biggest on google play (Super V... dumped: 2-24-2021"`（出售 3 家 VPN 服务数据，其中之一为 Google Play 最大应用 SuperVPN，脱库日期 2021-02-24）
> * 样本与联系话术：`"(if you need samples from a certain country pm me)"`（如需特定国家样本请私信我）、`"looking to purchse? pm ... on telegram"`（有意购买请在 Telegram 私信）

![阶段 4 实景（报告原图）：黑客论坛售卖 SuperVPN、GeckoVPN 与 ChatVPN 2100 万用户数据库帖文截图（来源：Cybernews.com）](../../../../assets/report_screenshots/p1_perm/www-kaspersky-com-afe8a48a7a_e26fcdde.png)

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [SuperVPN, GeckoVPN, and ChatVPN Free Android Apps Leak 21 Million Users' Device Data](https://www.kaspersky.com/blog/supervpn-geckovpn-chatvopn-leak/39029)
