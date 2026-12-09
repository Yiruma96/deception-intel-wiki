# [事件] NGate 捷克全球首个在野非Root NFC中继ATM盗刷木马

* **攻击类型**：移动银行木马与非接触式 NFC 实时中继盗刷（退税短信钓鱼引流 + PWA/WebAPK 隐蔽分发 + 假冒银行客服语音协同 + WebView 凭据窃取 + 基于开源 `NFCGate` 的非 Root 实体卡 NFC 流量中继 ATM 取现）
* **活跃时间与地区**：2023 年 11 月下旬起持续活跃（早期投放恶意 PWA 与 WebAPK），**2024 年 3 月 6 日**起首次发现部署 `NGate` 恶意 Android 应用，直至 2024 年 3 月一名嫌疑人在布拉格被捕后活动暂告停滞（ESET 报告于 2024 年 8 月 22 日发布）；主要波及**捷克（Czechia）**，定向针对当地**三家主要银行**客户（含捷克 Raiffeisenbank 与 ČSOB 银行，以及涉 George 网银客户）。2023 年 11 月至 2024 年 3 月间共发现 **6 款** `NGate` 样本与 **5 个**钓鱼网站；捷克警方逮捕的一名 **22 岁**嫌疑人随身携带 **160,000 捷克克朗**现金（逾 **6,000 欧元** / 约 **6,500 美元**），警方指该笔赃款仅来自最后 **3 名受害者**，实际总损失预计远高于此。
* **涉事软件与样本**：
  * **恶意家族与检出名称**：`NGate`（`Android/Spy.NGate.A`、`Android/Spy.NGate.B`、`Android/Spy.NGate.C`），核心集成德国达姆施塔特工业大学学生开发的开源研究工具 `NFCGate`。
  * **统一样本特征**：全部 6 个样本均未上架 Google Play，共用包名 `rb.system.com` 与同一开发者签名证书（SHA-1 指纹：`0C799950EC157BB775637FB3A033A502F211E62E`），并硬编码统一钓鱼跳转入口 `https://client.nfcpay.workers[.]dev/?key=<唯一key>`（例如 `?key=8e9a1c7b0d4e8f2c5d3f6b2`）。
  * **6 个样本文件与 SHA-1 哈希**：
    * `csob_smart_klic.apk` — `7225ED2CBA9CB6C038D8615A47423E45522A9AD1`（`Android/Spy.NGate.B`）
    * `csob_smart_klic.apk` — `66DE1E0A2E9A421DD16BD54B371558C93E59874F`（`Android/Spy.NGate.C`）
    * `george_klic.apk` — `DA84BC78FF2117DDBFDCBA4E5C4E3666EEA2013E`（`Android/Spy.NGate.C`）
    * `george_klic-0304.apk` — `E7AE59CD44204461EDBDDF292D36EEED38C83696`（`Android/Spy.NGate.C`）
    * `rb_klic.apk` — `103D78A180EB973B9FFC289E9C53425D29A77229`（`Android/Spy.NGate.A`）
    * `rb_klic.apk` — `11BE9715BE9B41B1C8527C9256F0010E26534FDB`（`Android/Spy.NGate.C`）
  * **仿冒分发与钓鱼域名**：分发站 `raiffeisen-cz[.]eu`（`91.222.136[.]153`，Hosting Ukraine LTD，2024-03-05 首见）、`app.mobil-csob-cz[.]eu`（`185.104.45[.]51`，Hosting Ukraine LTD，2024-03-12 首见）；钓鱼网关 `client.nfcpay.workers[.]dev`（`104.21.7[.]213`，Cloudflare，2024-03-03 首见）；下游银行钓鱼页 `rb.2f1c0b7d.tbc-app[.]life`、`geo-4bfa49b2.tbc-app[.]life`、`rb-62d3a.tbc-app[.]life`、`csob-93ef49e7a.tbc-app[.]life`、`george.tbc-app[.]life`。
  * **中继与 C&C 基础设施**：`nfc.cryptomaker[.]info`（`185.181.165[.]124`，Serverius，2024-02-21 首见）、`172.187.98[.]211`（Divya Quamara，2024-04-07 首见），通过非标准 TCP 端口 `5566` 外传 NFC 流量。
  * **运行权限条件**：受害者手机**无需 Root**，依赖 Android ISO/IEC 14443 NFC 读卡能力、WebView 与网络外联；攻击者侧需使用**已 Root 的定制 Android 设备**以模拟实体卡片。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：退税钓鱼短信引流与 PWA / WebAPK 第一轮凭据窃取

* **行为序列与强迫交互**：
  1. 攻击者向随机手机号群发诱饵短信，谎称收件人存在可申领退还的所得税多缴款项，短信内附指向仿冒捷克银行官网或高仿 Google Play 页面的短命钓鱼域名链接（如 `raiffeisen-cz[.]eu`、`app.mobil-csob-cz[.]eu`）。
  2. 2023 年 11 月初期，钓鱼页诱导受害者通过 Chrome、Firefox、Edge 或 Opera 浏览器安装高仿银行图标的 **PWA** 快捷方式；随后攻击者升级为让 Chrome 自动打包生成的 **WebAPK**（桌面图标移除浏览器角标，外观与原生银行 App 一致，且手动安装无需触发“允许安装未知来源应用”系统授权）。
  3. 受害者打开恶意 PWA/WebAPK 后，全屏呈现仿冒银行登录页面，套取受害者网银账号与登录凭据，使攻击者先行取得受害者网银账户控制权。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * ESET 与捷克警方披露初期引流以“可追回多缴所得税（退税）”为幌子（`"under the guise of a false assertion that there is an overpayment of income tax that the victim can reclaim"`），并在仿冒商店或银行网页提示用户更新并安装应用（`"asks them to update and install a malicious WebAPK"` / 浏览器弹窗 `"Install app"`）。报告说明未获取到涉案短信原件与当局留存截图。

#### 阶段 2：假冒银行风控致电制造恐慌，诱导二次侧载 `NGate` APK

* **行为序列与强迫交互**：
  1. 攻击者凭借第一阶段窃得的网银凭据验证并侵入受害者账户后，主动拨打受害者电话并冒充银行员工，告知对方“账户已遭入侵（很可能由先前短信引起）”，以真实已发生的入侵事实换取受害者信任并制造紧迫感。
  2. 假客服以“保护资金安全、修改银行卡 PIN 码并核验实体银行卡”为由，通过第二条短信发送 `NGate` APK 下载链接，引导受害者绕过 Google Play 侧载安装恶意应用（如 `rb_klic.apk`、`csob_smart_klic.apk`、`george_klic.apk`）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 假冒银行员工在通话中声称受害者账户已失陷，并要求其使用另一款移动端“安全/核验”应用改密验卡以保护资金（`"To 'protect' their funds, the victim was requested to change their PIN and verify their banking card using a mobile app – NGate malware"`）。

#### 阶段 3：端内 WebView 套取 PIN 码并诱导开启 NFC 将实体银行卡贴靠手机背面

* **行为序列与强迫交互**：
  1. 受害者启动 `NGate` 后，应用内置的 WebView 根据硬编码 URL 及专属 `key` 参数重定向至对应银行的高仿钓鱼界面（如 `csob-93ef49e7a.tbc-app[.]life` 等）。
  2. 钓鱼界面提示受害者填写银行客户编号（client ID）、出生日期（date of birth）及银行卡 PIN 码（结合警方通报，受害者系按“输入旧 PIN 码以设定新 PIN 码”的指令提交真实卡密）。
  3. 随后界面明确引导受害者开启手机 NFC 功能，并将实体支付卡紧贴在智能手机背面（backside of their smartphone）保持静止，直至恶意应用完成读卡识别。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * `NGate` 端内钓鱼页依次指示受害者输入网银客户 ID、出生日期与卡片 PIN 码，开启手机 NFC，并将实体支付卡贴靠于手机背面直至应用识别成功（`"asks them to turn on the NFC feature on their smartphone. Then, victims are instructed to place their payment card at the back of their smartphone until the malicious app recognizes the card"`）。

![阶段 3 实景（报告原图）：ESET 报告配图——手持实体 EMV 芯片银行卡贴近非接 NFC 读卡设备示意](../../../assets/report_screenshots/p1_perm/www-welivesecurity-com-61b0f62751_93347960.png)

#### 阶段 4：非 Root NFC 流量实时中继、异地 ATM 模拟取现与兜底转账

* **行为序列与强迫交互**：
  1. 受害者手机（无需 Root）在贴卡瞬间通过 `NGate` 集成的 `NFCGate` 中继能力读取符合 ISO/IEC 14443 标准的银行卡 NFC 通信数据，经 TCP 端口 `5566` 实时发送至中继服务器（`nfc.cryptomaker[.]info` 或 `172.187.98[.]211`）。
  2. 守候在支持 NFC 的 ATM 机或非接终端旁的攻击者使用已 Root 的定制 Android 手机接收中继信号，在本地模拟出受害者实体银行卡，并输入此前窃取的真实 PIN 码当场支取现金或完成非接支付（攻击者亦可利用先期掌握的网银权限同步调高取款限额）。
  3. 若 NFC 中继或 ATM 取现未能成功，攻击者则启用备用收割路径，直接登录受害者网银账户将资金转账至外部控制账户。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **WebView + JS 接口替代传统 C&C 指令架构**：`NGate` 不依赖传统远控指令通道，而是将硬编码入口 `https://client.nfcpay.workers[.]dev/?key=<唯一ID>` 嵌入 WebView，由钓鱼网页响应直接通过 JavaScript 接口调用 Android 原生函数，完成设备型号/Android 版本/NFC 状态探测、中继服务器配置与 NFC 中继模式开启。
* **开源 `NFCGate` 能力裁剪实现非 Root 受害端中继**：虽然 `NFCGate` 的流量捕获与卡模拟等功能通常要求 Root 权限，但 `NGate` 仅调用其单向流量转发（relay）能力，使普通未 Root 的受害者手机即可充当读卡转发端；实际卡模拟仅在攻击者所持 Root 设备端执行，通信经非标准端口 `5566` 直连中继服务器（早期由钓鱼网页动态下发服务器地址，后期样本直接硬编码进 APK）。
* **单包壳多目标快速复用**：全部 6 个公开样本复用同一包名 `rb.system.com` 与同一开发者证书（`0C799950EC157BB775637FB3A033A502F211E62E`），仅通过替换应用名、图标及请求参数 `key` 即可映射至不同银行的高仿 WebView 钓鱼页。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [NGate Android malware relays NFC traffic to steal cash - ESET WeLiveSecurity](https://www.welivesecurity.com/en/eset-research/ngate-android-malware-relays-nfc-traffic-to-steal-cash)
* [ThreatFabric: Ghost Tap NFC Relay Cash-Out Tactic](https://www.threatfabric.com/blogs/ghost-tap-new-cash-out-tactic-with-nfc-relay)
