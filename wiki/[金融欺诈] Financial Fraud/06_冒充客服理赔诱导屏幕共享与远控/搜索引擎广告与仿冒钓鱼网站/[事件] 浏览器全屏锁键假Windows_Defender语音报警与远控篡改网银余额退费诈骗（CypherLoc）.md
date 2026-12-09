# [事件] 浏览器全屏锁键假 Windows Defender 语音报警与远控篡改网银余额退费诈骗（CypherLoc）

* **攻击类型**：金融欺诈 · 浏览器锁屏恐吓诈骗（Scareware / Tech Support Scam）与远控退费诈骗（Refund Fraud）
* **活跃时间与地区**：2024–2026（美国司法部起诉案件涉案周期跨度达 9 年；微软 DCU 联合日本 JC3 与印度 CBI 于 2025-05-28 收网；Forcepoint、Barracuda、Netskope、Microsoft Edge、Push Security 于 2026-03 至 2026-11 持续监测） · 全球桌面端（重点波及美国、日本、德国、澳大利亚等国中老年群体与企业办公用户；Netskope 统计 2026-08-31 至 2026-09-14 两周内波及至少 619 家组织与 457 个诈骗主机，其中美国约占 62%、日本 16%、澳大利亚 14%，依托 250+ Google Ads 广告系列与至少 284 个合法发布商站点投放；Barracuda 自 2026 年初监测约 280 万次 `CypherLoc` 攻击；Forcepoint 拦截 100,000+ 封自欺骗钓鱼邮件；微软 DCU 自 2024 年 5 月起累计协助下线约 66,000 个恶意域名与 URL，2025 年 5 月印度 CBI 在 19 处地点突袭逮捕 6 名骨干并捣毁 2 个非法呼叫中心，该行动涉及的 200 名受影响者中约 90% 年龄在 50 岁以上；Push Security 于 2026-11-01 至 2026-11-20 统计显示技术支持诈骗占其调查真实阳性告警的 48.7%，其中 `GhostCursor` 占 78%；FBI IC3 数据显示 2023 年 60 岁以上美国老年人此类损失近 5.9 亿美元，2025 年全美接报 47,794 起技术与客服支持诈骗，损失总额达 21.3 亿美元）
* **涉事软件与样本**：
  * **浏览器锁屏与投放套件**：`CypherLoc`、`GhostCursor`、`Help TDS`、ClickFix / `IClickFix` 框架（在 3,800+ 个被入侵 WordPress 站点投递 `NetSupport Manager`）、`XXEVITE`（Windows 分支推送 `ScreenConnect` 或 `FleetDeck`，macOS 分支跳转凭据钓鱼页）
  * **伪装前端与界面**：`Windows Defender Security Center` / `Microsoft Defender` / `Windows Defender セキュリティセンター`、`Microsoft Windows Firewall`、Apple 仿冒商店告警页、加载过渡页及伪装网店 `ShopEase`、假冒银行克隆帮助中心（含 `Verify Call`、`Fraud Report` 按钮）、伪装人机验证的浏览器通知授权弹窗
  * **被滥用的合法签名远控工具（RMM）**：`UltraViewer`、安装版及便携版 `AnyDesk`、`ConnectWise ScreenConnect`、`Windows Quick Assist`、`TeamViewer`、`LogMeIn` / `LogMeIn Resolve`、`Datto`、`Splashtop`、`Atera`（`EVENTBITE.msi`）、`FleetDeck`、`RemSupp`、`NetSupport Manager`
  * **披露域名与基础设施 IOC（节选）**：Azure 静态网站托管载荷（Forcepoint 披露）：`hxxps://bumalocif[.]z7[.]web[.]core[.]windows[.]net/`（重定向至 `uopcv94wr9vp[.]html#ldeOMF0t0VoPJuv4`）、`tuyayafana[.]z31[.]web[.]core[.]windows[.]net`、`zosewayeri[.]z38[.]web[.]core[.]windows[.]net`、`bipewaga[.]z32[.]web[.]core[.]windows[.]net`、`fuvesepiwo[.]z1[.]web[.]core[.]windows[.]net`、`tisocadoy[.]z1[.]web[.]core[.]windows[.]net`、`cezuyibiva[.]z33[.]web[.]core[.]windows[.]net`、`dolivava[.]z4[.]web[.]core[.]windows[.]net`、`yubofanow[.]z27[.]web[.]core[.]windows[.]net`、`bogavunow[.]z22[.]web[.]core[.]windows[.]net`、`teereayi[.]z22[.]web[.]core[.]windows[.]net`、`barafido[.]z14[.]web[.]core[.]windows[.]net`、`diyozinela[.]z13[.]web[.]core[.]windows[.]net`、`nusumitetu[.]z23[.]web[.]core[.]windows[.]net`、`tedepacoc[.]z1[.]web[.]core[.]windows[.]net`、`zizozemeca[.]z31[.]web[.]core[.]windows[.]net`、`yocadisil[.]z1[.]web[.]core[.]windows[.]net`、`depudetuz[.]z43[.]web[.]core[.]windows[.]net`、`mubereceg[.]z16[.]web[.]core[.]windows[.]net`、`nusedaduf[.]z33[.]web[.]core[.]windows[.]net`；另有 383+ 个银行帮助中心克隆域名、350+ 个 QuickBooks 仿冒域名及 IT 主题 `.top` 租户
  * **虚假支持热线与界面虚构标识**：`(0101) 55138-72525`、`(0101)-50590-37228`、`(080) 9291 8124`、`(0101) 22561 28455`；检测编号 `Detection ID: #WK02BDF6L`、错误代码 `2V7HGTVB`、`#0x268d3`、虚构恶意进程名 `Ads.financetrack(1).exe`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（自欺骗邮件、Google 恶意广告、通知滥用与反扫描门控）

* **行为序列与强迫交互**：
  1. **自欺骗钓鱼邮件投递（Forcepoint / Barracuda 观测）**：针对日本与德国企业用户的活动中，攻击者利用 SMTP 协议允许发件人、信封发件人与收件人字段一致的特性，发送主题为 `No-Reply` 的自欺骗邮件绕过邮件过滤，伪装内部系统警告“账户已被禁用”，诱导用户点击托管于 Azure 的链接（如 `hxxps://bumalocif[.]z7[.]web[.]core[.]windows[.]net/`）。另一退费变体则发送高额杀软自动续费账单邮件（如声称 `Malwarebytes Ultimate Protection` 已扣费 `$276.50 USD`）制造恐慌，或采用不含恶意链接的回调钓鱼（Callback Phishing）邮件直接留置虚假客服电话。
  2. **Google Ads 付费广告与 TDS 流量过滤（Netskope / Push Security 观测）**：受害者在正常浏览高流量地图、天气、房产、文档托管和体育网站时，点击通过 `googleads.g.doubleclick.net` 分发的 Google 广告（URL 携带 `gclid`、`gad_source`、`gad_campaignid` 归因参数）；部分流量亦来源于被入侵的 WordPress 站点、恶意插件及停放域名（Parked Domains）。点击先进入 `Help TDS` 等流量分发系统（TDS），按访问者 IP、地理位置、浏览器、操作系统与时段筛除安全扫描器与沙箱，随后将目标用户重定向至欺诈页（90% 的欺诈站点单日即轮换弃用）。
  3. **恶意网站通知滥用与人机验证诱导（Microsoft Edge Blog 观测）**：部分诱饵页面伪装“验证你不是机器人”等误导性步骤，诱导用户点击浏览器通知权限请求框中的 `Allow`（允许）；此后即便受害者关闭原始网页，恶意站点仍可持续通过系统级浏览器通知反复推送假病毒警报，将用户拉回恐吓页面。
  4. **无害过渡页伪装与行为/哈希门控（Netskope / Barracuda 观测）**：Netskope 捕获的落地页先展示全屏白色加载遮罩（含旋转加载图标与 `Cancel`/`Continue` 按钮），用户点击后呈现商品卡片与图库完整的正常在线商店 `ShopEase`；后台脚本则通过 `mousemove` 事件监听真实鼠标移动，或检查 URL `#hash` 片段密钥与 HMAC-SHA256 签名，仅在条件满足时于浏览器内存中解密真正载荷并覆盖当前页面，否则中止执行或跳转空白页，从而逃避无交互静态爬虫检测。
* **真实诱骗原话 / 界面文案**：

> **【自欺骗账户禁用邮件文案（Forcepoint 披露）】**
> * `"Your account is disabled. If you see this page, your entire account has been disabled. Find out why."`（你的账户已被禁用。如果你看到此页面，说明你的整个账户已被禁用。请查看原因。）
>
> **【虚假高额续费账单邮件文案（退费诈骗引流话术）】**
> * `"Your order for Malwarebytes Ultimate Protection has been confirmed. The total amount of $276.50 USD has been successfully charged."`（你的 Malwarebytes Ultimate Protection 订单已确认。总金额 276.50 美元已成功扣款。）
>
> **【加载过渡页界面文案（Netskope 披露）】**
> * `"Loading… Please wait"`（加载中……请稍候） / 按钮 `"Cancel"`（取消）、`"Continue"`（继续）
>
> **【原文转述话术（Microsoft Edge Blog 披露）】**
> * 诱导开启通知权限的页面常以欺骗性步骤要求用户证明自己不是机器人（asking you to prove you are not a robot），引导其点击通知授权弹窗中的“允许（Allow）”选项。

#### 阶段 2：浏览器全屏锁键、高仿系统报警与语音施压

* **行为序列与强迫交互**：
  1. **动态换肤与实时公网 IP 心理施压**：解密后的脚本根据操作系统生成对应欺诈界面——Windows 端高仿 `Windows Defender Security Center`（日本定向活动中使用全日语界面，借助生成式 AI 完成本地化翻译与弹窗自动生成）及 `Microsoft Windows Firewall` 多重叠加警告框，macOS 端则换肤为仿冒 Apple 官方商店与系统告警。页面加载时同步抓取并高亮展示受害者的真实公网 IP 地址、地理位置（如 `Shinagawa, Japan`）与 ISP 信息，配合虚假的“木马扫描”进度与无效登录框（输入账号密码毫无响应），制造“设备已被实时定位锁定”的紧迫感。
  2. **全屏接管与键盘/光标锁死**：一旦受害者在页面任意位置（或伪装的确认身份按钮、`GhostCursor` 诱导按钮）点击鼠标，脚本立即调用 `requestFullscreen()` 强制进入全屏模式，彻底遮蔽浏览器地址栏、标签页、关闭按钮及系统任务栏；随即隐藏鼠标指针，禁用右键菜单，并调用浏览器 `Keyboard.lock()` API 截获并吞噬 `Esc`、`F5`、`F11`、`F12` 等所有退出与调试快捷键。任何试图关闭标签页或离开页面的操作都会触发浏览器的原生 `beforeunload` 确认弹窗携带欺诈警告，或立即打开新标签页、重载当前页并重锁全屏。
  3. **循环警报语音与浏览器人为卡顿**：页面在点击、全屏或重载时自动循环播放高分贝警报声及本地化预录语音（如日语 MP3 警示音频），严禁受害者关机或重启；同时启动多个陷入死循环的 Web Workers 或在检测到开发者工具打开时触发资产重载与重复布局计算，使浏览器剧烈卡顿、画面闪烁甚至崩溃，强化“电脑已严重中毒锁死”的错觉，迫使受害者拨打屏幕醒目展示的假冒技术支持电话。
* **真实诱骗原话 / 界面文案**：

> **【全屏假 Windows Defender 告警页文案（Forcepoint 披露英译文本）】**
> * `"Please contact the support center immediately. A technical specialist will assist you. If you do not take action, your PC will be disabled for security reasons."`（请立即联系支持中心。技术专家将为您提供协助。如果您不采取行动，出于安全原因您的电脑将被禁用。）
> * `"Windows Defender – Security Alert! A dangerous Trojan malware has been detected. (Detection ID: #WK02BDF6L) As part of security protection, your device has been locked. Technical Support: (0101) 55138‑72525"`（Windows Defender – 安全警报！检测到危险的木马恶意软件。（检测编号：#WK02BDF6L）作为安全防护的一部分，您的设备已被锁定。技术支持：(0101) 55138-72525）
>
> **【全屏锁死页面预录语音台词（Forcepoint 披露英译文本）】**
> * `"Your computer has been locked. Your IP address was used to access a website containing personal information theft viruses without your knowledge or consent. To unlock your computer, please contact support immediately. Do not shut down or restart your computer, as this may lead to data loss or personal information theft. The computer lock is intended to stop illegal activity. Please call support right away."`（您的计算机已被锁定。在您不知情或未同意的情况下，您的 IP 地址被用于访问包含个人信息窃取病毒的网站。要解锁计算机，请立即联系支持人员。请勿关闭或重启计算机，否则可能导致数据丢失或个人信息被盗。锁定计算机旨在阻止非法活动，请立即致电支持。）
>
> **【日本实景弹窗日文原话（微软安全报告截图实证）】**
> * `"Windows Defender セキュリティセンター — Microsoft Windows ファイアウォールの警告！トロイの木馬型スパイウェアに感染したPC（エラーコード: 2V7HGTVB）この PC へのアクセスはセキュリティ上の理由からブロックされています。サポートに電話する: (0101)-50590-37228"`（Windows Defender 安全中心 — Microsoft Windows 防火墙警告！感染木马型间谍软件的电脑（错误代码：2V7HGTVB）出于安全原因，对本电脑的访问已被阻止。致电支持：(0101)-50590-37228）
> * `"Address IP: 146.70.201.239 1/11/2024, 5:29:52 PM / Location: Shinagawa, Japan / ISP: M247 Europe SRL — このPCへのアクセスはセキュリティ上の理由でブロックされています。Windowsヘルプライン：(0101) 22561 28455"`（IP 地址：146.70.201.239……出于安全原因，对本电脑的访问已被阻止。Windows 帮助热线：(0101) 22561 28455）
> * `"WindowsDefender-セキュリティ警告 — トロイの木馬スパイウェアアラート:エラーコード:#0x268d3 このPCへのアクセスはセキュリティ上の理由でブロックされています。Windowsサポートに連絡する:(080) 9291 8124（今すぐ無料登録ラインにお電話ください）"`（WindowsDefender-安全警告 — 木马间谍软件警报：错误代码：#0x268d3 出于安全原因，对本电脑的访问已被阻止。联系 Windows 支持：(080) 9291 8124（请立即拨打免费注册热线））
>
> **【黑色全屏锁死遮罩文案（Netskope 披露）】**
> * `"Do not restart or operate the computer… call immediately"`（请勿重启或操作计算机……请立即致电）

![阶段 2 实景（报告原图）：日本地区伪造 Windows Defender 安全中心与防火墙拦截弹窗合集（展示错误代码 2V7HGTVB、#0x268d3、受害者 IP 定位及伪造支援电话）](../../../assets/report_screenshots/p3_ff/blogs-microsoft-com-aee896b6d9_45d36364.png)

#### 阶段 3：电话接通筛查、合法远控植入与事件查看器/网银界面篡改

* **行为序列与强迫交互**：
  1. **呼叫中心接听与目标筛查**：受害者拨打屏幕上的虚假技术支持热线后，电话转接至境外非法呼叫中心（如微软 DCU 溯源定位、印度 CBI 查处的印度境内外协作呼叫中心）。冒充微软技术人员或银行反欺诈专员的坐席接通后，部分团伙先核验受害者邮编等信息以筛除反诈研究员，随后电话指导受害者按住退出键解除全屏锁死。
  2. **诱导下载安装合法签名远控工具（RMM）**：坐席要求受害者访问官网或会话加入页下载并安装绑定攻击者试用账号的合法签名 RMM 软件——如 `UltraViewer`（Push Security 对 `Help TDS` 号码的实测通话中即要求安装此工具）、`ConnectWise ScreenConnect`、`TeamViewer`、`LogMeIn`、`Quick Assist` 或便携版 `AnyDesk`（单文件绿色版无需管理员权限即可作为普通用户运行，随后常再诱导安装完整版以实现持久化）。部分针对银行客户的变体则引导受害者进入克隆银行帮助中心，点击 `Verify Call` 或 `Fraud Report` 按钮并输入坐席口述验证码后自动释放远控程序。由于安装程序带合法厂商数字签名且经用户主动运行，终端 EDR 与网络侧往往不予拦截。
  3. **曲解系统日志伪造入侵证据**：远控接管桌面后，坐席打开 Windows 系统自带的 `Event Viewer`（事件查看器），将正常的系统警告与错误日志指认为“木马或黑客正在窃取数据”的铁证，借此推销高价虚假安全清理与长期护航服务。
  4. **退费分支：黑屏遮挡与网银 HTML 余额篡改**：在 DOJ 起诉书披露的退费诈骗（Refund Fraud）流程中，坐席以“办理软件自动扣费退款”或“系统补偿”为由，引导受害者在自己电脑上登录真实的网上银行账户；随后利用远控工具开启“黑屏遮挡”（隐私屏）蒙蔽受害者视线，直接通过浏览器开发者工具篡改网银页面本地 HTML DOM 中的余额数字，或在后台将受害者本人储蓄账户资金暗中转入其支票账户，撤除黑屏后伪造出“财务操作失误，本应退还 `$400` 却误转入 `$40,000`”的假象。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（Push Security / 退费诈骗案例披露）】**
> * 坐席在远程连接后指称电脑可能已感染安全威胁，黑客可能借此窃取敏感数据（`"computer might have been infected with security threats that can lead to hackers stealing data"`）。
> * 在退费诈骗分支中，坐席谎称由于自己/财务人员操作失误多退了数万美元“若不退回将被公司开除且全家生计受损”，以苦肉计恳求并威逼受害者立即退还所谓“多退差额”。

#### 阶段 4：资金收割洗钱或企业内网横向渗透

* **行为序列与强迫交互**：
  1. **“退还差额”与高价支持费资金洗出**：被“账户多出巨款”假象或系统感染恐吓蒙蔽的受害者，在坐席全程电话施压与严禁挂断的指令下，将自己真实存款或信用资金通过银行电汇、线下购买多张高额礼品卡并口述卡密、操作比特币 ATM 机汇款，乃至将大额现金打包通过快递寄往指定钱骡地址，最终蒙受巨额财产损失。
  2. **企业终端凭据窃取与勒索软件投放**：当受害者使用企业办公设备中招时，攻击者借助合法 RMM 通道直接获得键盘级交互权限，除支付/银行欺诈外，还常趁机导出凭证、收集特权账户证书与文件服务器数据并转售给初始访问代理商（IAB），甚至进一步部署勒索软件（微软应急响应团队在 79% 的勒索软件事件中均发现 RMM 工具被滥用，例如 `STAC4749` 活动最终投放了 `Chaos` 勒索软件）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段独立新增逐字话术，主要延续阶段 3 坐席在通话中实时发出的保密、禁挂机及汇款/购卡/寄现操作指令。

---

### 真实样本静态逆向与代码对抗特征

* **URL `#hash` 门控与 CryptoJS 内存解密流（Barracuda & Forcepoint 联合逆向）**：
  * 载荷以 Base64 编码隐藏在看似无害的 HTML 节点中，解码后得到 `36,912` 字节的二进制流，精确划分为三段：`[IV (16 字节) | AES 密文 (36,864 字节) | HMAC-SHA256 (32 字节)]`。
  * 关键执行与反篡改逻辑（Barracuda 提取）：
    ```javascript
    // 1. 提取隐藏 DOM 中的加密载荷并检查 URL #hash 门控参数
    // document.getElementById('enc_...') -> blobNode.textContent.trim()
    if (!blob || !location.hash) { /* 中止执行并跳转至空白页 */ }

    // 2. Base64 解析并切分前 16 字节 IV
    CryptoJS.enc.Base64.parse(blob);
    raw.words.slice(0, 4);

    // 3. 计算 IV + 密文的 HMAC-SHA256 进行完整性校验，不匹配则自毁擦除页面
    CryptoJS.HmacSHA256(iv.concat(c), h);
    CryptoJS.enc.Hex.stringify(...);

    // 4. 从 URL #hash 提取密钥（如 #ldeOMF0t0VoPJuv4，NUL 填充至 32 字节）执行 AES-256-CBC 解密
    CryptoJS.AES.decrypt(..., CryptoJS.SHA256(location.hash.slice(1)));
    CryptoJS.enc.Utf8.stringify(decrypted);

    // 5. 立即从地址栏与浏览历史中抹除解密密钥，并在内存中动态执行、替换原页面 DOM
    history.replaceState(...);
    (0, eval)(code);
    ```
* **两阶段 `mousemove` 门控与跨平台载荷加载（Netskope 逆向）**：
  * 页面注册 `mousemove` 监听器过滤无光标移动的自动化沙箱/安全爬虫；仅当捕获真实鼠标移动后，使用页面内硬编码的第一把 AES 密钥解密隐藏 C2 源地址，随后调用 `loadSecret()` 根据受害者 UA 区分 Windows 或 macOS 拉取加密锁屏载荷，并用第二把 AES 密钥在浏览器内存中完成解密组装（无文件落地或原始 HTML 跨网传输）；若 C2 不可达或解密报错，则静默维持 `ShopEase` 伪装商店界面。
* **浏览器全屏锁死与分析干扰机制**：
  * 调用 `requestFullscreen()` 隐藏地址栏/标签栏并隐藏鼠标指针；调用浏览器 `Keyboard.lock()` 吞噬 `Esc`、`F5`、`F11`、`F12` 等快捷键并拦截右键菜单与 `beforeunload` 事件。
  * 生成多个运行死循环的 Web Workers 造成浏览器假死卡顿；若检测到开发者工具（如 Network 面板）开启，则反复重载资源、重启媒体管线与触发重排，制造分析噪声并诱发浏览器崩溃对话框。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [DOJ Press Release: Anchorage man, Indian national charged in nine-year tech-support refund fraud scheme (2025-08)](https://www.justice.gov/usao-ak/pr/anchorage-man-indian-national-charged-nine-year-fraud-money-laundering-scheme)
  * [Microsoft On the Issues: International law enforcement and Microsoft dismantle transnational scam network (2025-06-05)](https://blogs.microsoft.com/on-the-issues/2025/06/05/microsoft-dismantle-transnational-scam)
  * [Forcepoint X-Labs: Scareware Campaign Targets Business Users in Japan and Germany (2026-03)](https://www.forcepoint.com/blog/x-labs/scareware-campaign-targets-japan-germany)
  * [Barracuda Threat Spotlight: CypherLoc, an advanced browser-locking scareware targeting millions (2026-05-20)](https://blog.barracuda.com/2026/05/20/threat-spotlight-cypherloc-scareware)
  * [Netskope Threat Labs: A Fake Security Locker, Delivered by Google Ads (2026-09)](https://threatlabs.netskope.com/blog/2026/09/a-fake-security-locker-delivered-by-google-ads)
  * [Microsoft Edge Blog: How Scareware blocker uncovered malicious notification abuse (2026-11-02)](https://blogs.windows.com/msedgedev/2026/11/02/client-side-threat-detection-how-scareware-blocker-uncovered-malicious-notification-abuse)
  * [Push Security: Inside tech support scams, Push's most-detected enterprise attack (2026-11)](https://pushsecurity.com/blog/analyzing-tech-support-scams)
