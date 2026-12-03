# [事件] iOS 日历订阅（.ics）病毒恐吓弹窗与 dataaccessd 废弃日历域名接管投毒

* **攻击类型**：高危权限诱导
* **活跃时间与地区**：2024–2026 · 全球超 400 万台 iPhone / iPad / Mac 终端
* **涉事软件与样本**：`Balada Injector` 网页劫持脚本、跨 454 个恶意日历域名复用的设备指纹脚本（`e05c546f30212173ba878c31bbd8b93216cab1e847676b7bae870719f37dd7a5`）、`webcal://` 投递域（`mos3.biz`、`mo17.biz`、`topwebsites1d.com`）及 iOS 后台守护进程 `dataaccessd/1.0`

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 受害者访问被植入混淆脚本的站点或点击流氓广告跳转页，屏幕弹出伪造人机验证遮罩，且即使点击右上角 `X` 或拒绝也会循环跳往备用 `.biz` / `.bid` 域名。 | **【伪装人机验证强迫点击弹窗】**<br>诱导点击「Click Allow」唤起系统原生 `webcal://` 日历订阅确认框（按钮为「Cancel」与「Subscribe」）。 |
| **2. 诱导进入/下载** | 攻击者故意将日历订阅标题设为**纯空白字符、`Events` 或 `Amazon`**，把下方真实恶意服务器地址挤出弹窗可视区域，诱使用户误触 `Subscribe` 写入系统级「已订阅日历」账户（企业 MDM 甚至无法枚举或拦截个人添加的该类订阅）。 | — |
| **3. 端内强迫交互** | 由于 iOS 由本机守护进程 `dataaccessd/1.0` 周期性直连外部服务器拉取 `.ics` 文件（另有黑产抢注已过期的正规赛事/节假日日历域名直接投毒），攻击者无需任何后续交互即可向锁屏与通知中心密集轰炸全天候日程震动警报，谎称手机已中毒或遭黑客入侵。 | **【原生锁屏日历日程中毒恐吓原话】**<br>「Your iPhone has been hacked」<br>「Clear your iPhone from malicious attacks!」<br>「Click NOW to secure your iPhone!」<br>「you may be exposed online, use a VPN to fix it」 |
| **4. 盗刷/收割** | 诱导受害者点击日程内附带的“一键杀毒”链接，安装将家庭网络变为黑产住宅代理节点的流氓 VPN、订阅高价自动扣费清理软件（Fleeceware）或填入信用卡信息（新近变种还在日程备注暗藏针对端侧 AI 总结功能的越狱提示词）。 | — |

### 汇聚信源与样本
* [AVG Signal: iPhone Calendar Virus — What Is It and How Do You Get Rid of It? (2024)](https://www.avg.com/en/signal/remove-iphone-calendar-virus)
* [Bitsight TRACE Research: The Hidden Dangers of Calendar Subscriptions — 4 Million Devices at Risk (2025)](https://www.bitsight.com/blog/hidden-dangers-calendar-subscriptions-4-million-devices-risk)
* [Bitsight TRACE Research: Unsubscribed Doesn't Mean Disconnected — Persistent Risk of Calendar Domains (2025)](https://www.bitsight.com/blog/cyber-risk-from-calendar-subscriptions)
* [Malwarebytes: Fake Calendar Invites Are Spreading — How to Remove & Prevent Them (2025-11)](https://www.malwarebytes.com/blog/news/2025/11/fake-calendar-invites-are-spreading-heres-how-to-remove-them-and-prevent-more)
