# [事件] Storm-1865 仿冒酒旅平台差评与客服工单诱导酒店员工运行窃密器

* **攻击类型**：ClickFix 命令诱导与商业邮件钓鱼（仿冒酒旅 OTA 平台差评投诉、预订咨询与账户验证）投递远控与信息窃密木马
* **活跃时间与地区**：2023 年初起团伙活跃（2023 年针对酒店住客、2024 年针对电商买家）；2024 年 12 月旅游旺季前夕起开启仿冒 Booking.com 的 ClickFix 专项行动（截至 2025 年 2 月仍持续活跃），2025 年 11 月越南国家旅游局（VNAT）再通报面向元旦及春节档期住宿业的同类大规模攻击 · 北美、大洋洲、南亚与东南亚（含越南）、北欧/南欧/东欧/西欧 · 仅越南境内在线订房平台接入的住宿服务商即达**数万家**（涵盖酒店、民宿与度假村）
* **涉事软件与样本**：
  * **威胁集群**：`Storm-1865`（使用 Gmail、iCloud Mail 及 OTA/电商站内信通道投递；越南 BKAV 另观测到同类 ClickFix 借 Attack-as-a-Service 模式投递 `PureRAT`）
  * **仿冒平台**：`Booking.com`、`Expedia` 等在线旅游代理（OTA）平台
  * **投递载荷与恶意家族**：`XWorm`、`Lumma stealer`、`VenomRAT`、`AsyncRAT`、`Danabot`、`NetSupport RAT`、`PureRAT`（通过 `mshta.exe` 拉取并执行 PowerShell、JavaScript 或 PE 可执行载荷）
  * **已知 C2 服务器 IP（Microsoft 2025-03 披露）**：
    * `92.255.57[.]155`、`185.7.214[.]54`（投递 `XWorm`）
    * `147.45.44[.]131`、`31.177.110[.]99`、`87.121.221[.]124`（投递 `Danabot`）
    * `176.113.115[.]170`、`176.113.115[.]225`（投递 `LummaStealer`）
    * `185.149.146[.]164`（投递 `AsyncRAT`）
  * **已知样本哈希（SHA-256，Microsoft 披露 Danabot 样本）**：
    * `01ec22c3394eb1661255d2cc646db70a66934c979c2c2d03df10127595dc76a6`
    * `f87600e4df299d51337d0751bcf9f07966282be0a43bfa3fd237bf50471a981e`
    * `0c96efbde64693bde72f18e1f87d2e2572a334e222584a1948df82e7dcfe241d`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：精准筛选酒旅从业人员并发送仿冒 OTA 平台钓鱼邮件

* **行为序列与强迫交互**：
  1. **Storm-1865 酒店从业者定向行动（2024 年 12 月–2025 年 2 月）**：攻击者事先筛选酒店及住宿业机构中日常负责对接 `Booking.com` 的前台、预订与客服人员，冒充 `Booking.com` 官方、潜在住客或平台合作方发送高仿真邮件。邮件诱饵题材覆盖住客差评投诉（negative guest reviews）、潜在住客咨询、线上推广机会及账户核验通知等。
  2. 邮件正文中嵌入跳转链接，或随信附带一个内嵌恶意链接的 **PDF 附件**，声称点击即可跳转至 `Booking.com` 商户后台处理对应工单。
  3. **越南住宿业春节前夕扩散变体（2025 年 11 月 VNAT / BKAV 通报）**：攻击者趁新年及农历春节订房高峰前夕，批量仿冒 `Booking.com` 与 `Expedia` 官方界面发送极难辨别的欺诈邮件，除内含恶意链接外，部分邮件还附带伪装成发票或预订信息的恶意 **Excel 附件**，诱导缺乏网络安全培训的前台与预订人员点击或打开。
* **真实诱骗原话 / 界面文案**：

> **【仿冒 OTA 邮件常用主题行（VNAT 通报原话）】**
> * `"booking confirmation"`（预订确认）
> * `"customer complaint"`（客户投诉）
> * `"payment update"`（付款更新）
> * `"reservation cancellation"`（预订取消）
>
> **【原文转述话术】**
> * **Storm-1865 酒店定向诱饵（Microsoft 报告转述）**：邮件冒充 Booking.com 官方或潜在住客，提及住客差评投诉、准住客入住请求、线上推广机会及账户安全验证，并在链接或 PDF 附件中声称点击后将跳转至 Booking.com 处理相关事项。

#### 阶段 2：高仿透明叠加背景的假 CAPTCHA 人机验证页

* **行为序列与强迫交互**：
  1. 酒店员工点击邮件或 PDF 中的链接后，浏览器跳转至攻击者控制的高仿网页。
  2. 该网页以隐约可见的高仿 `Booking.com` 正规后台界面作为底层背景，在其上方叠加一层伪造的 CAPTCHA 人机验证弹窗。
  3. 这种「官方背景 + 额外安全验证」的视觉叠加设计，刻意营造 `Booking.com` 启用了增强安全核验的假象，使员工放松警惕并服从后续操作指令。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 钓鱼网页以假错误提示或人机验证指引呈现，诱导目标相信需要按页面步骤「修复问题」或完成 Booking.com 的额外验证检查才能进入商家后台页面。

#### 阶段 3：ClickFix 剪贴板投毒与快捷键诱导执行 `mshta.exe`

* **行为序列与强迫交互**：
  1. 在假 CAPTCHA 弹窗界面中，网页脚本悄悄将一段恶意命令写入受害者系统的剪贴板（Clipboard）。
  2. 页面随即展示 ClickFix 操作步骤，提示员工按下指定键盘快捷键（如 `Win + R`）调出 Windows「运行（Run）」窗口，并将剪贴板中已准备好的指令粘贴进去回车执行（该交互由用户手工触发，从而绕过传统邮件网关与自动化下载拦截，并在本地留下 `RunMRU` 注册表记录）。
  3. 命令执行后直接调用 Windows 原生二进制程序 `mshta.exe` 从远端下载并启动恶意代码，依载荷配置进一步拉起 PowerShell、JavaScript 或可执行文件（PE）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * **ClickFix 操作引导（Microsoft 报告转述）**：钓鱼页在将恶意命令写入系统剪贴板的同时，提示用户使用键盘快捷键打开 Windows「运行」窗口，并粘贴启动剪贴板中的指令（"prompted to use a keyboard shortcut to open a Windows Run window, then paste and launch a command that the phishing page adds to the clipboard"）。

#### 阶段 4：多家族窃密器与远控木马植入及酒店财务/支付凭证收割

* **行为序列与强迫交互**：
  1. `mshta.exe` 成功运行后，依具体样本分支向酒店员工终端投递多种商品化恶意软件，包括 `XWorm`、`Lumma stealer`、`VenomRAT`、`AsyncRAT`、`Danabot`、`NetSupport RAT`，以及 BKAV 在越南住宿业袭击中披露的 `PureRAT`。
  2. 恶意载荷在后台调用 Windows 数据保护接口（DPAPI）等机制窃取浏览器保存的密码、Cookie 会话、酒旅平台商户后台登录凭据及客户支付卡/财务数据，同时利用远控模块维持长期潜伏监控并开展横向扩展攻击。
  3. 攻击者利用盗得的酒店 OTA 商户后台权限与客户支付数据实施后续金融欺诈与未经授权的盗刷扣款（延续 Storm-1865 自 2023 年以来的财务盗窃与欺诈变现链路）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（此阶段为全后台静默窃密、远控潜伏及后续金融盗刷）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Phishing campaign impersonates Booking.com, delivers a suite of credential-stealing malware (Storm-1865) - Microsoft](https://www.microsoft.com/en-us/security/blog/2025/03/13/phishing-campaign-impersonates-booking-com-delivers-a-suite-of-credential-stealing-malware)
  * [Authorities warn of cyberattack targeting accommodation facilities (Expedia/OTA ClickFix) - VietNamNet](https://vietnamnet.vn/en/authorities-warn-of-cyberattack-targeting-accommodation-facilities-2467539.html)
