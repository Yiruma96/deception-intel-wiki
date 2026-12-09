# [事件] macOS Sequoia封堵Control加右键打开快捷绕过后假安装器全面换装隐私设置Open Anyway图示案

* **攻击类型**：高危权限诱导 · 假安装器 Gatekeeper 手动放行图示诱导、伪造系统密码框窃密与 ClickFix 脚本执行诱骗
* **活跃时间与地区**：2024 年 8 月（macOS Sequoia 取消 Control+右键放行快捷方式）至 2026 年 11 月持续演变（报告更新于 2026-11-20；溯源涵盖 2020 年 8 月 Shlayer 伪装更新、2023 年 4 月 Atomic Stealer 售卖及 2026 年 4 月 ClickFix 新变体）· 全球 macOS 用户（涉及 Sequoia、Tahoe 26 及 Golden Gate 27）· Atomic Stealer 曾在 Telegram 以 1,000 美元/月报价售卖，可窃取超 50 种浏览器加密货币钱包扩展数据
* **涉事软件与样本**：伪装载体涵盖假视频播放器、编解码器或 Adobe Flash Player 更新、免费格式转换器、假“Mac 清理工具”、破解软件、热门软件仿冒版本及仿冒 Homebrew 开发者站点；提及恶意家族包括 **Atomic macOS Stealer（AMOS / Atomic Stealer）** 与 **Shlayer**（曾获 Apple 公证，开发者证书于 2020-08-28 被吊销）；原文未披露具体包名、SHA-256 哈希或 C2 域名

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：搜索广告、盗版站与诈骗弹窗引流

* **行为序列与强迫交互**：
  1. 攻击者通过搜索引擎广告、盗版站点、仿冒正规开发者官网（如 2020 年 8 月仿冒 Homebrew 站点分发伪装 Adobe Flash Player 更新的 Shlayer）或恐吓弹窗接触 macOS 用户。
  2. 诱饵覆盖假视频播放器、编解码器/Flash 更新、免费转换器、假“Mac 清理工具”、破解应用及仿冒热门软件，诱骗用户主动下载安装或复制命令。
* **真实诱骗原话 / 界面文案**：

> **【诈骗弹窗与钓鱼网页诱饵原文】**
> * `"your Mac is infected"`（“您的 Mac 已感染”）
> * `"free up disk space"`（“释放磁盘空间”）
>
> **【原文转述话术】**
> * 广告、盗版页与弹窗以需要升级视频播放器、安装 `"codec"`（编解码器）或 Adobe Flash 更新、运行 `"Mac cleaners"`（Mac 清理工具）或完成虚假验证步骤为借口，引导用户下载假安装器或执行指定操作。

#### 阶段 2：假安装器改版展示「Privacy & Security → Open Anyway」分步图示绕过 Gatekeeper

* **行为序列与强迫交互**：
  1. 用户首次启动互联网下载的未公证假安装器时，macOS Gatekeeper 会阻断运行并弹出安全警告。
  2. 自 macOS Sequoia（2024）起，苹果取消“按住 Control 点击被拦截应用并选择打开”的旧版快捷绕过方式，改为强制前往 **System Settings > Privacy & Security** 点击 **Open Anyway**；假安装器随即全面换装，直接在界面中展示对应路径的精确步骤图示，手把手诱导用户手动放行。
  3. 另一分支 ClickFix 则彻底规避 Gatekeeper：通过钓鱼页诱导受害者将命令粘贴进 Terminal；2026 年 4 月 Malwarebytes 披露的变体进一步改为直接唤起 **Script Editor** 加载预置脚本（投放 Atomic Stealer），使受害者无需接触 Terminal 及其在 macOS Tahoe 26.4 新增的粘贴拦截提示。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 假安装器附带分步操作图示，精确指导受害者进入「System Settings > Privacy & Security（系统设置 > 隐私与安全性）」并点击「Open Anyway（仍要打开）」以绕过 Gatekeeper 安全拦截。
> * ClickFix 网页通过虚假验证步骤或「`"free up disk space"`（释放磁盘空间）」提示，诱导受害者把恶意命令粘贴至 Terminal，或在 Script Editor 中运行现成脚本。

#### 阶段 3：伪造系统密码框诱导输入开机密码与权限/持久化落地

* **行为序列与强迫交互**：
  1. 受害者手动放行假安装器或执行脚本后，Atomic Stealer 等窃密木马随即弹出伪造的系统密码输入框，诱骗用户输入 Mac 登录密码以解锁系统钥匙串（Keychain），输入后程序通常无任何正常的可见功能表现。
  2. 广告软件与木马同时借助登录项、应用后台活动、启动代理/守护进程目录、配置描述文件（Device Management）或浏览器扩展建立持久化，部分恶意程序还会借机获取辅助功能（Accessibility）、完全磁盘访问（Full Disk Access）或录屏与系统音频录制权限。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 窃密木马在启动后弹出伪造的 macOS 系统密码提示框，冒充正常安装授权请求诱导受害者键入本机登录密码。

#### 阶段 4：钥匙串、浏览器 Cookie、加密钱包窃取与广告劫持收割

* **行为序列与强迫交互**：
  1. Atomic Stealer 在数分钟内收集并外传 Keychain 密码、浏览器保存密码、自动填充信息、可用于绕过密码与双因素认证的会话 Cookie、Desktop 与 Documents 目录文件，以及 50 余款浏览器加密货币钱包扩展数据。
  2. 广告软件与浏览器劫持程序篡改默认搜索引擎与主页、注入广告、安装恶意浏览器扩展或借配置描述文件锁定浏览器设置；部分假安装器还会作为二阶段入口投放后门与远控木马。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [macOS Sequoia Gatekeeper Changes and Fake Installer Open Anyway Step-by-Step Lures](https://mlq.ai/academy/cybersecurity-tips/how-to-check-for-malware-on-mac)
