# [事件] 浏览器全屏锁键假 Windows Defender 语音报警与远控篡改网银余额退费诈骗（CypherLoc / Help TDS）

* **攻击类型**：金融欺诈
* **活跃时间与地区**：2024–2026 · 全球桌面端（北美、日本、德国及欧洲中老年与企业用户，FBI IC3 统计年报案损失逾 21.3 亿美元）
* **涉事软件与样本**：浏览器锁屏套件 `CypherLoc`、`GhostCursor`、`Help TDS`、仿冒商店前导页 `ShopEase` 及被滥用的白签名远控软件（`UltraViewer`、便携版 `AnyDesk`、`ConnectWise ScreenConnect`、`Quick Assist`）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 通过 Google 搜索广告、拼写抢注域名或伪装账户禁用/杀软自动扣费 `$276.50` 账单邮件引流；页面先校验真实鼠标轨迹并从 URL `#hash` 内存解密 DOM，规避静态安全扫描。 | **【账户禁用与虚假高额续费账单引流】**<br>「Your account is disabled. If you see this page, your entire account has been disabled. Find out why.」<br>「Your order for Malwarebytes Ultimate Protection has been confirmed. The total amount of $276.50 USD has been successfully charged.」 |
| **2. 诱导进入/下载** | 用户首次点击页面任意处即触发 `requestFullscreen()` 全屏铺满高仿 `Windows Defender Security Center` 蓝屏报警层，隐藏鼠标指针、调用 `Keyboard.lock()` 吞噬 `Esc`/`F11`/`F12` 按键，并循环播放高分贝警报与预录语音逼迫拨打屏幕上的免费技术支持热线（坐席接通后先问邮编核验筛除反诈人员）。 | **【全屏锁死禁关机恐吓弹窗与循环语音台词】**<br>弹窗：「Windows Defender – Security Alert! A dangerous Trojan malware has been detected. (Detection ID: #WK02BDF6L) As part of security protection, your device has been locked.」<br>语音播报：「Your computer has been locked... Do not shut down or restart your computer, as this may lead to data loss or personal information theft. Please call support right away.」 |
| **3. 端内强迫交互** | 电话坐席诱导受害者长按退出全屏后下载合法签名的 `UltraViewer`、`AnyDesk` 或 `ScreenConnect`，打开系统 `Event Viewer` 把正常系统日志指认为黑客入侵证据推销高价清理服务；在“退费”分支中，坐席让受害者登录网上银行，趁黑屏遮挡直接在浏览器本地篡改网银前端 HTML 余额（或把储蓄户资金暗转至支票户），伪造“财务手误把 `$400` 退成了 `$40,000`”假象。 | **【伪造木马感染与“误退巨款”苦肉计】**<br>「computer might have been infected with security threats that can lead to hackers stealing data.」<br>谎称多退了数万美元将被公司开除，恳求并威逼受害者立即退还“差额”。 |
| **4. 盗刷/收割** | 受害者信以为真，将自己账户内的真实存款通过电汇、礼品卡、比特币 ATM 或快递寄送现金包裹“退还差额”洗出。 | — |

### 汇聚信源与样本
* [DOJ Press Release: Anchorage man, Indian national charged in nine-year tech-support refund fraud scheme (2025-08)](https://www.justice.gov/usao-ak/pr/anchorage-man-indian-national-charged-nine-year-fraud-money-laundering-scheme)
* [Microsoft On the Issues: International law enforcement and Microsoft dismantle transnational scam network (2025-06-05)](https://blogs.microsoft.com/on-the-issues/2025/06/05/microsoft-dismantle-transnational-scam/)
* [Forcepoint X-Labs: Scareware Campaign Targets Business Users in Japan and Germany (2026-03)](https://www.forcepoint.com/blog/x-labs/scareware-campaign-targets-japan-germany)
* [Barracuda Threat Spotlight: CypherLoc, an advanced browser-locking scareware targeting millions (2026-05-20)](https://blog.barracuda.com/2026/05/20/threat-spotlight-cypherloc-scareware)
* [Netskope Threat Labs: A Fake Security Locker, Delivered by Google Ads (2026-09)](https://threatlabs.netskope.com/blog/2026/09/a-fake-security-locker-delivered-by-google-ads)
* [Microsoft Edge Blog: How Scareware blocker uncovered malicious notification abuse (2026-11-02)](https://blogs.windows.com/msedgedev/2026/11/02/client-side-threat-detection-how-scareware-blocker-uncovered-malicious-notification-abuse/)
* [Push Security: Inside tech support scams, Push's most-detected enterprise attack (2026-11)](https://pushsecurity.com/blog/analyzing-tech-support-scams)
