# [事件] macOS AMOS借搜索广告仿冒Parallels与Arc假安装器窃密（Cyble）

* **攻击类型**：搜索广告仿冒投毒与凭据窃取 · macOS 信息窃密木马（涉及初始访问、凭据窃取与数据外传）
* **活跃时间与地区**：2023 年 4 月首次发现至 2024 年 1 月持续活跃（Cyble 报告发布于 2024 年 1 月 25 日） · 面向全球 macOS 用户；AMOS 在 Telegram 的月度租用价格由 1,000 美元上涨至 3,000 美元，且同期地下论坛出现此前据称售价 500 美元的 Chrome 过期 Cookie 恢复免费方案
* **涉事软件与样本**：恶意家族 Atomic macOS Stealer（AMOS）；仿冒应用与钓鱼域名包括 Parallels Desktop（`hxxps://parallelsdesktop[.]pro`）、CleanMyMac（`hxxps://cleanmymac[.]pro/`）、Arc Browser（`hxxps://arcbrowser[.]pro/`）、Pixelmator Pro（`hxxps://pixelmator[.]pics/`）；报告分析核心样本 `ArcBrowser.dmg`（SHA-256: `f81f1dfc07e5b84cd158ed24ec60ac43a2d2427835d4d1a21b8f8622b7b706a6`）及同名仿冒安装包（`CleanMyMac-Apps.dmg`、`Install-Parallels-Desktop.dmg`、`Pixelmator-pro.dmg`）；共享 C2 基础设施 `5[.]42[.]65[.]108:80`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：搜索广告引流至高仿官方下载页

* **行为序列与强迫交互**：
  1. 攻击者通过 Google Ads 投放恶意搜索广告，定向覆盖搜索热门正版或破解版 Mac 软件的用户。
  2. 用户点击误导性广告后跳转至仿冒 Parallels Desktop、CleanMyMac、Arc Browser 或 Pixelmator Pro 官网的钓鱼页面。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 钓鱼站点仿冒上述知名 Mac 应用官方界面，引导搜索正版或破解软件的用户下载伪装安装器（原文未以正文文本摘录广告及页面逐字文案）。

#### 阶段 2：诱导下载并手动执行恶意 DMG 安装包

* **行为序列与强迫交互**：
  1. 受害者从钓鱼站点下载与目标软件同名的假冒 `.dmg` 安装镜像（如 `ArcBrowser.dmg`）。
  2. 受害者在本地手动打开并运行镜像中的恶意载荷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：弹出密码提示框套取 macOS 系统密码

* **行为序列与强迫交互**：
  1. 恶意安装器运行后向用户展示系统密码输入提示，诱导受害者交出本机系统密码，为后续钥匙串访问及深度窃密创造条件。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 运行假冒 DMG 文件后，程序弹出附带提示信息的密码输入框以索取用户 macOS 系统密码（原文提示内容仅见于报告配图，正文未转录逐字文案）。

#### 阶段 4：多源凭据收割、数据外传与过期 Cookie 复活

* **行为序列与强迫交互**：
  1. 载荷调用系统内置信息工具收集主机软硬件及显示配置，并在运行时动态解密内部敏感字符串。
  2. 依次提取 Chromium 系浏览器、Safari 与 Firefox 的 Cookie、登录凭据及表单历史，遍历多款加密钱包目录，并从 macOS 钥匙串读取 Chrome 关联凭据。
  3. 借助 AppleScript 文件抓取模块收集备忘录、Safari Cookie 及桌面/文档目录中的文本、图片与密钥类文件（累计大小限制在 10 MB 以内），同时截取屏幕画面。
  4. 将汇总日志打包为 ZIP 归档经 80 端口回传至共享 C2 服务器；新版 AMOS 同步集成 Google Chrome 过期 Cookie 恢复服务，借助令牌机制重新激活已失效会话以维持账号劫持。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **字符串运行时解密**：样本对关键字符串实施加密混淆，在执行阶段动态还原，提升静态分析难度。
* **模块化凭据与配置采集**：样本内置独立的系统配置信息采集流程、Firefox 配置文件解析逻辑（`fivenet()`）、多浏览器与加密钱包凭据提取模块及 macOS 钥匙串凭据读取逻辑。
* **限容 AppleScript 文件抓取与截屏**：通过 AppleScript 协调 Finder 将目标敏感文件归集至用户目录下名为 `fg` 的文件夹，并以 10 MB 作为累计容量上限以防外传超时，随后附带桌面截图一并归档。
* **统一回传与会话复活机制**：由 `sentdata()` 携带固定 UUID 标识向 C2 服务器发送压缩归档；同期 AMOS 生态引入的 Chrome 过期 Cookie 恢复机制依赖提取浏览器 OAuth 令牌与账户标识来重建有效会话，且同类窃密家族（如 Xehook Stealer）在数日内迅速跟进集成。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Cyble (2024-01-25) — Uncovering Atomic Stealer (AMOS) Strikes and Dead Cookies Restoration](https://cyble.com/blog/uncovering-atomic-stealer-amos-strikes-and-the-rise-of-dead-cookies-restoration)
