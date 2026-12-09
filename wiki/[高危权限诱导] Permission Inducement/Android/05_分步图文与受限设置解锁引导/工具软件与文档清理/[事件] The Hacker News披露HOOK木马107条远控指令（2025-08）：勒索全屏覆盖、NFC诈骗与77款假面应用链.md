# [事件] The Hacker News披露HOOK木马107条远控指令（2025-08）：勒索全屏覆盖、NFC诈骗与77款假面应用链

* **攻击类型**：高危权限诱导、金融覆盖与勒索遮罩（Android 银行木马与假面应用分发）
* **活跃时间与地区**：2025 年 8 月 26 日由 The Hacker News 综合 Zimperium zLabs 与 Zscaler ThreatLabs 报告披露；波及全球 Android 用户，其中 HOOK 扩展至 107 条远控能力（新增 38 项），同期披露的 Anatsa 覆盖全球超 831 家银行与加密服务（含德国、韩国，较此前 650 家新增超 150 家），Google Play 共检出 77 款相关恶意及假面应用、累计安装超 1,900 万次（另提及 2025 年 3 月 Human Security 在商店检出 95 款 Harly 恶意应用）。
* **涉事软件与样本**：主事件家族为 HOOK（评估衍生自源码泄漏的 ERMAC 银行木马，报告截图样本伪装名为 `waptap`，经钓鱼网站与仿冒 GitHub 仓库分发，同渠道亦见 ERMAC 与 Brokewell）；关联家族包括 Anatsa（伪装文件管理器投放器包名 `com.synexa.fileops.fileedge_organizerviewer`）、Joker 及 Harly 假面应用（Maskware）；核心滥用无障碍服务、短信收发与悬浮窗顶层绘制权限；原文未披露具体 C2 域名与文件哈希。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒渠道投递与官方商店假面应用伪装

* **行为序列与强迫交互**：
  1. HOOK 通过钓鱼站点及仿冒 GitHub 仓库大规模投放恶意安装包；同期 Anatsa 等家族则以实用工具或文件管理器（如 `com.synexa.fileops.fileedge_organizerviewer`）伪装上架 Google Play，利用表层正常功能规避审核与用户戒备。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：无障碍权限分步诱导与级联自批

* **行为序列与强迫交互**：
  1. 伪装应用（如 `waptap`）启动后弹出强制权限配置页，逐步指引受害者跳转系统“已安装的应用”菜单并开启无障碍完全控制权限。
  2. 获得无障碍授权后，恶意应用展示黑屏“资源上传”遮罩掩盖后台操作，并模拟点击为自身自动授予短信收发与顶层悬浮窗权限。
* **真实诱骗原话 / 界面文案**：

> **【应用内无障碍诱导文案（取自报告实景截图）】**
> * `"Permission Required"` / `"To ensure the app functions correctly, please complete the following steps:"` / `"1. Click the button below to open Settings."` / `"2. Select Installed apps."` / `"3. Find waptap and enable it."` / 按钮 `"Go to Settings"`（“需要权限：为确保应用正常运行，请完成以下步骤：1. 点击下方按钮打开‘设置’；2. 选择‘已安装的应用’；3. 找到 waptap 并启用。”）
>
> **【授权后伪装加载遮罩文案（取自报告实景截图）】**
> * `"Please wait, resources are being uploaded"`（“请稍候，正在上传资源”）

![阶段 2 实景（报告原图）：伪装应用 waptap 的无障碍分步诱导页、系统完全控制授权框及伪装资源加载黑屏遮罩](../../../../assets/report_screenshots/p1_perm/thehackernews-com-666d62f24c_8c56bfe4.png)

#### 阶段 3：多模态金融覆盖、手势窃听与 NFC/锁屏收割

* **行为序列与强迫交互**：
  1. HOOK 依托 107 项远控能力，在金融应用顶层弹出高仿登录覆盖页，并新增仿冒 Google Pay 绑卡覆盖页、伪造系统锁屏解锁界面、透明全屏手势记录覆盖层以及全屏 WebView 伪造 NFC 读卡界面（当前版本尚未实现 NFC 数据回传闭环）。
  2. 同步支持定向发送短信、实时屏幕流监控、前置摄像头拍照及窃取浏览器 Cookie 与加密货币钱包助记词。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 借助高仿 Google Pay 支付界面、设备解锁界面与全屏 NFC 刷卡提示页，诱骗受害者输入信用卡信息、锁屏密码/图案或贴近银行卡操作。

#### 阶段 4：远控全屏勒索覆盖阻断与施压变现

* **行为序列与强迫交互**：
  1. 攻击者可远程下发控制指令触发不可常规关闭的全屏勒索风格覆盖界面，展示恐吓性警告及动态拉取的收款钱包地址与勒索金额，胁迫受害者付款后方可由远端撤销遮罩。
* **真实诱骗原话 / 界面文案**：

> **【全屏勒索覆盖警示文案】**
> * `"WARNING"`（“警告”，界面同时动态展示控制端下发的加密钱包收款地址与赎金数额）

---

### 真实样本静态逆向与代码对抗特征

* **模块化能力融合架构**：HOOK 承袭 ERMAC 架构并将银行覆盖窃密、间谍监控、透明手势采集、伪造 NFC 引导与无加密式全屏勒索遮罩整合进同一远控体系，体现移动端金融木马向勒索与间谍复合化演进的趋势。
* **假面应用投递与静态混淆**：Anatsa 放弃远程动态拉取 DEX 方式，改为借由伪装文件管理器直接落地恶意安装，并利用畸形压缩包结构隐藏运行时释放的载荷以削弱静态分析检出率；Google 随后声明商店内已清除上述涉事应用并依托 Google Play Protect 针对已知版本提供默认防护。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [HOOK Android Trojan Adds Ransomware Overlays, Expands to 107 Remote Commands - The Hacker News](https://thehackernews.com/2025/08/hook-android-trojan-adds-ransomware.html)
