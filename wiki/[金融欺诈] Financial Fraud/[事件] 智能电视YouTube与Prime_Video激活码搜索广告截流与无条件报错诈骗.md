# [事件] 智能电视 YouTube / Prime Video / Roku 扫码激活搜索广告截流与无条件报错诈骗

* **攻击类型**：金融欺诈
* **活跃时间与地区**：2024–2026 · 北美与全球智能电视及流媒体用户
* **涉事软件与样本**：竞价搜索仿冒广告（Imposter Ads）、寄生在 `sites.google.com/view/ytbeactivate-help-center` / `activateyou` 等高权重域下的假激活门户及假冒电视技术支持呼叫中心（如 `CaliGeeks` 等）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 用户在新购智能电视上打开 `YouTube`、`Prime Video`、`Netflix` 或 `Roku` 时，电视大屏提示在手机访问 `youtube.com/activate` 输入 6–8 位激活码或扫码；大量用户将网址当作搜索词输入手机搜索引擎，被排在首位的付费仿冒广告或 Google Sites 寄生页截流。 | **【搜索置顶仿冒电视激活入口标题】**<br>「Youtube.com/Activate - Enter Youtube Activation Code.」<br>「Enter TV Code and enter the code shown on your screen. Follow the prompts to finish activation.」 |
| **2. 诱导进入/下载** | 受害者在仿冒页输入电视屏幕上的真实激活码点击提交后，前端脚本不做任何真实校验，**100% 无条件弹出「激活失败 / 设备未注册 / 网络连接故障」阻断弹窗**，高亮提示拨打屏幕上的客服专线处理。 | **【无条件激活失败阻断报错】**<br>固定弹出「Internet Connectivity Problem」或设备未注册报错，要求立即致电屏幕热线（如 `1-747-212-9168`）完成电视激活。 |
| **3. 端内强迫交互** | 假客服接通后谎称新电视必须缴纳一次性「智能电视设备注册费」或「账号防黑客安全保护费」方可解锁播放，向受害者手机发送支付链接或诱导购买多张百元面值礼品卡报出卡密，部分支线还要求安装远程协助软件控制手机或电脑。 | **【虚构电视注册费与防黑客礼品卡话术】**<br>「He said it was a $119 to register a smart tv... He send me a link to pay.」<br>「purchase three $100 Xbox gift cards to add “anti-hacking protection” to their account.」 |
| **4. 盗刷/收割** | 骗取 `$79.99–$249.99` 不等的虚假激活费、数百美元礼品卡及信用卡四要素后失联，而其实正版流媒体电视激活全程完全免费。 | — |

### 汇聚信源与样本
* [BBB Scam Alert: Don't fall for fake streaming service TV activation prompts (2025-04)](https://www.bbb.org/article/scams/26274-bbb-scam-alert-dont-fall-for-fake-streaming-service-activation-prompts)
* [BBB Scam Alert: Scammers may be targeting your smart TV via QR & activation codes (2025)](https://www.bbb.org/article/scams/28221-bbb-scam-alert-scammers-may-be-target-your-smart-tv)
* [BBB Scam Tracker Case #1082298: $119 Smart TV QR Code Registration Scam (2025-10-16)](https://www.bbb.org/scamtracker/lookupscam/1082298)
* [Mashable: YouTube Smart TV 'youtube.com/activate' Google Search Scam Investigation (2025)](https://mashable.com/article/youtube-com-activate-smart-tv-google-scam)
* [FTC Consumer Alert: Imposter Ads & QR Code Phishing Warnings (2026-09 / 2026-11)](https://consumer.ftc.gov/consumer-alerts/2026/11/tell-ftc-about-imposter-ads-online)
