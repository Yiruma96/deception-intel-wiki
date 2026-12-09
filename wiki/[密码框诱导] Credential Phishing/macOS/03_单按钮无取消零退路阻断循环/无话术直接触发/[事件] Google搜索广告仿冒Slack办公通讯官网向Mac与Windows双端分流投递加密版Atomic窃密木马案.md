# [事件] Google搜索广告仿冒Slack办公通讯官网向Mac与Windows双端分流投递加密版Atomic窃密木马案

* **攻击类型**：搜索引擎恶意广告（Search-based Malvertising）与跟踪模板流量过滤重定向 + 仿冒官网双端载荷投递（Windows MSIX 加载器 FakeBat / macOS 加密版窃密木马 Atomic Stealer）
* **活跃时间与地区**：2023年12月中旬（样本混淆升级与促销）至 2024年1月8日（Slack 恶意广告战役发现） · 全球（Google 搜索广告投放） · Atomic Stealer（AMOS）常规订阅价为每月 3,000 美元（2023年12月节日促销降至 2,000 美元）
* **涉事软件与样本**：
  * **仿冒目标与诱饵域名**：Slack（仿冒官网落地页 `slack[.]trialap[.]com`）；前置历史混淆样本曾伪装 `Notion-3.0.1-universal`（2023年12月12日与12月17日/18日上传 VirusTotal）
  * **恶意广告跳转链**：`ivchlo[.]gotrackier[.]com` → `red[.]seecho[.]net` → `slack[.]trialap[.]com`
  * **Windows 端载荷（FakeBat）**：下载 URL `slack[.]trialap[.]com/app/Slack-x86.msix`（MSIX 安装包），SHA-256 `49f12d913ad19d4608c1596cf24e7b6fff14975418f09e2c1ad37f231943fda3`，FakeBat C2 `ads-strong[.]online`
  * **macOS 端载荷（Atomic Stealer / AMOS 加密更新版）**：下载 URL `slack[.]trialap[.]com/app/Slack-Apps.dmg`（DMG 磁盘映像），SHA-256 `18bc97e3f68864845c719754d2d667bb03f754f6e87428e33f9c763a8e6a704a`，C2 服务器 `5.42.65[.]108`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：Google 搜索恶意广告投放与跟踪模板多跳过滤

* **行为序列与强迫交互**：
  1. 2023年12月中旬（约12月17日）Atomic Stealer 开发者发布载荷加密更新以隐藏敏感字符串（如 C2 IP 地址 `5.42.65[.]108`）规避检测规则；节假日投放短暂下降后，2024年1月8日安全研究人员监测到结合 FakeBat 战术的新一轮 Google 搜索恶意广告战役。
  2. 攻击者在 Google 搜索购买仿冒知名办公通讯软件 Slack 的搜索广告。
  3. 广告链接借助广告跟踪模板（tracking templates）对访问流量进行筛选，并将受害者依次经 `ivchlo[.]gotrackier[.]com` 与 `red[.]seecho[.]net` 等多重重定向节点过滤后，再引导至恶意落地页。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：高仿 Slack 下载页向 Windows 与 Mac 双端分流投递载荷

* **行为序列与强迫交互**：
  1. 经重定向过滤的真实访客最终进入高仿 Slack 官方下载页面 `slack[.]trialap[.]com`。
  2. 该钓鱼站点同时提供面向 Windows 与 macOS 用户的下载入口，同一域名下的开放目录分别存放双端恶意载荷：面向 Windows 用户下发 MSIX 安装包 `slack[.]trialap[.]com/app/Slack-x86.msix`（FakeBat 加载器）；面向 macOS 用户下发磁盘映像 `slack[.]trialap[.]com/app/Slack-Apps.dmg`（加密混淆版 Atomic Stealer）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：macOS 端诱导打开恶意 DMG 并弹窗索取系统密码

* **行为序列与强迫交互**：
  1. Mac 受害者下载并打开恶意磁盘映像 `Slack-Apps.dmg`。
  2. DMG 内包含指导用户打开安装程序的操作说明，并在运行后弹出对话框要求受害者输入其 macOS 系统密码。
  3. 受害者一旦误信伪装、在弹窗中输入本机系统密码，即向窃密木马开放对受访问权限限制的本地敏感文件与凭据存储区的读取能力。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 恶意 DMG 文件内附有引导用户打开该文件的操作指示，并弹出对话框要求用户输入其系统密码（"The malicious DMG file contains instructions for users to open the file as well as a dialog window asking them to enter their system password."）。

#### 阶段 4：加密混淆窃密与回连 C2 外传凭据、钱包及会话 Cookie

* **行为序列与强迫交互**：
  1. 新版 Atomic Stealer 采用字符串加密混淆机制，隐藏了此前明文暴露的浏览器、加密钱包路径及 C2 服务器等关键特征，静态字符串分析难以直接提取目标与外传地址。
  2. 获取系统密码与受限文件访问权后，木马在沙箱动态执行中收集受害者的系统密码、加密货币钱包数据以及浏览器 Cookie（可用于通过会话令牌劫持账户，其开发者于圣诞夜在后台面板新增名为 `Google Restore` 的反注销 Google 会话还原特性）。
  3. 窃密所得数据被外传至攻击者控制的 C2 服务器 `5.42.65[.]108`（Windows 端 FakeBat 载荷则回连 `ads-strong[.]online`）。

![阶段 4 实景（报告原图）：VirusTotal 样本对比显示 2023 年 12 月更新前后的 AMOS 样本及明文暴露的 C2 地址 5.42.65.108](../../../../assets/report_screenshots/p1_perm/www-malwarebytes-com-1d89826708_3dd00f82.png)

* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向受害者的话术（注：报告披露 AMOS 开发者在地下 Telegram 频道及后台面板向购买者发布的促销与 Cookie 功能更新公告分别为 `"Welcome. From today until December 31, 2023, the price for a subscription to Atomic MacOs Stealer is only $2000 . Happy New Year!"` 与 `"Hi everyone, the panel has released an update with a new feature – Google Restore, it is located instead of the old page Cookies Convertor. In brief – implemented anti-unlogin Google."`）。

---

### 真实样本静态逆向与代码对抗特征

* **字符串与载荷加密对抗（2023年12月17日更新）**：对比 2023年12月12日（`Notion-3.0.1-universal`）与 12月17日的 Mach-O 样本可见，早期样本在二进制字符串中直接以明文包含 `http2debugcrypto/tlssafari/saf1FileGrabber` 等模块标识与 C2 IP `5.42.65.108`；12月17日及本次 2024年1月 `Slack-Apps.dmg` 样本引入了新的加密与混淆例程，彻底隐藏了浏览器、钱包和 C2 服务器相关明文字符串以绕过静态检测规则，仅在沙箱动态执行阶段才会解密并外连 `5.42.65[.]108`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Atomic Stealer rings in the new year with updated version via Slack malvertising](https://www.malwarebytes.com/blog/threat-intel/2024/01/atomic-stealer-rings-in-the-new-year-with-updated-version)
