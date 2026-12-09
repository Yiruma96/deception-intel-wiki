# [事件] Trend Micro MDR实证与Kandji样本溯源：macOS Sequoia封死破解DMG“仍要打开”路径倒逼12哈希轮换右键引导全面转向终端粘贴案

* **攻击类型**：高危权限诱导 · macOS Gatekeeper 攻防演进（多态哈希轮换未签名 DMG 右键引导 → macOS Sequoia 强阻断 → 终端复制粘贴绕过）
* **活跃时间与地区**：2023 年初首次发现，2024 年 1–3 月由 Kandji（现 Iru）披露 12 哈希轮换 DMG 变体（截至 2024-01-20 在 Telegram 以每月 3,000 美元按月售卖；2024-03-01 仍在高频更新），2025 年 7 月观测实网案例并于 2025 年 9 月 4 日由 Trend Micro MDR 实证 macOS Sequoia 拦截倒逼终端转型 · 全球 macOS 个人与企业终端
* **涉事软件与样本**：Atomic macOS Stealer（AMOS，检出名 `Trojan.MacOS.Amos.PFH`、`TrojanSpy.MacOS.AMOS.MANP`；隐藏主载荷 `.helper` SHA-1：`41008d8a157784dfdde11cac20653b1af2ee8cd9`；Trend Micro 追踪组织为 Water Daruanak）。
  * **早期多态 DMG 体系（Kandji 溯源）**：动态域名根目录托管无害欢迎页，子目录 `/name` 与 `/name/files` 共托管 12 枚每次下载均具独立哈希的未签名 DMG（含 `CrackSetup.dmg` 至 `CrackSetup-6.dmg`、`CrackInstaller.dmg`、`hendro.dmg`、`riesling.dmg`、`vera.dmg`、`whiskey.dmg`、`zinfandel.dmg`，例如 `CrackSetup.dmg` SHA-256：`c988fd14753a8ee73d5c2747e4deeda8ef798deeb747435a112744d243cfb7ba`、`CrackInstaller.dmg` SHA-256：`ed46d8865491e81d14197eafc71165eb0358086680a604e4bf6fe9c6372e741c`），内含经 XOR 混淆的通用 Mach-O 二进制。
  * **Sequoia 时代双轨转型体系（Trend Micro 实证）**：破解软件引流站 `haxmac[.]cc`（伪装 `CleanMyMac`）、轮换 `.cfd` 跳转域、动态着陆页（`ekochist[.]com`、`misshon[.]com`、`toutentris[.]com`）、假安装包（`Installer_v.2.13.dmg` 等）、终端脚本域（`goatramz[.]com`、`letrucvert[.]com`、`halesmp[.]com`）及外传节点（`sivvino[.]com` 等）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：无害首页掩护与破解软件多态分发引流

* **行为序列与强迫交互**：
  1. **早期掩护托管（Kandji 案例）**：攻击者持续轮换分发 URL；若访客误入网站根目录，仅看到正常的无害欢迎界面，而真正的未签名恶意 DMG 隐藏在 `/name` 与 `/name/files` 两个子目录中（各 6 枚，共 12 枚），借不同哈希规避传统基于文件哈希的检测。
  2. **2025 年破解软件生态引流（Trend Micro 案例）**：受害者在破解软件站 `haxmac[.]cc` 搜索并点击下载破解版 `CleanMyMac`，经由短生命周期 `.cfd` 跳转域进行系统指纹识别后，被重定向至每次访问均轮换的 AMOS 着陆页（如 `misshon[.]com`、`ekochist[.]com`、`toutentris[.]com`）。
* **真实诱骗原话 / 界面文案**：

> **【破解软件站伪装下载按钮文案】**
> * `"Download Now"`（中文直译：“立即下载”）
>
> **【着陆页安装按钮文案】**
> * `"Download for MacOS"`（中文直译：“下载 macOS 版本”）

![阶段 1 实景（报告原图）：Trend Vision One 遥测记录受害者经 Google Chrome 访问破解软件站 haxmac.cc](../../assets/report_screenshots/p1_perm/www-trendmicro-com-a8364513e4_51e75e42.png)

#### 阶段 2：传统未签名 DMG“右键打开”诱骗与 Sequoia 封死“仍要打开”路径

* **行为序列与强迫交互**：
  1. **旧版 GUI 拆盾路径（Kandji 溯源）**：下载上述 12 枚多态 DMG 之一并打开后，挂载窗口呈现类似常规第三方应用商店外软件的安装弹窗，诱导受害者对内部 Mach-O 可执行文件执行“右键点击并打开（right-click and open）”以绕过默认双击限制。
  2. **macOS Sequoia 硬阻断实证（Trend Micro MDR 测试）**：在 macOS Sequoia 15.5（ARM）与 15.6 环境中运行未公证恶意 `.dmg` 安装器（如 `Installer_v.2.13.dmg`）时，Gatekeeper 不仅立即中断安装并提示无法验证不含恶意软件；即便用户进入 `System Settings > Privacy & Security` 手动点击 `Open Anyway`（仍要打开）试图强行放行，系统依然阻断执行，使传统基于 `.dmg` 图形向导的感染路径全面受阻。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（早期 DMG 挂载窗口引导）】**
> * 挂载未签名 DMG 后弹出外观类似常规 App Store 外部应用的安装窗口，诱导用户右键点击其中的可执行文件并选择打开以完成安装。

![阶段 2 实景（报告原图）：AMOS 从破解软件引流、双轨投递分化到持久化与数据外传的完整演进链路](../../assets/report_screenshots/p1_perm/www-trendmicro-com-a8364513e4_5d162413.png)

#### 阶段 3：倒逼转向终端复制粘贴绕过与伪造弹窗交互

* **行为序列与强迫交互**：
  1. 面对 macOS Sequoia 对未公证 `.dmg` 的严格封堵，攻击者在着陆页将核心转化路径全面转向**终端复制粘贴（Terminal-based）**安装方式：引导受害者打开 Apple Terminal，粘贴页面动态生成的远端脚本下载命令执行 `install.sh`（源自 `goatramz[.]com` 或 `letrucvert[.]com`），从而直接绕过 Gatekeeper 图形界面拦截。
  2. 早期 Mach-O 变体在执行后还会主动弹出伪造错误提示框掩饰后台运行；2025 年终端脚本变体则落地 `/tmp/update`（AppleScript），自动关闭终端后弹出伪造的 `"System Preferences"` 密码框反复套取正确管理员密码，并紧接触发 `"Terminal"` 控制 `"Finder"` 的系统 TCC 权限提示框诱导点击 `"Allow"`。
* **真实诱骗原话 / 界面文案**：

> **【早期 Mach-O 样本伪造运行报错弹窗原话（Kandji 解码还原）】**
> * `"Some error occurred while running the application."`（中文直译：“运行该应用程序时发生某些错误。”；按钮文案：`"OK"`）
>
> **【原文转述话术（Sequoia 转型后的终端粘贴与假密码框引导）】**
> * 着陆页引导受害者复制动态终端命令并粘贴至 Apple Terminal 执行以安装破解软件；随后终端关闭并弹出伪造的 `"System Preferences"`（“系统偏好设置”）对话框，要求输入系统密码以继续，输错则反复弹窗直至验证通过。

#### 阶段 4：系统级持久化驻留与全量凭据资产窃取

* **行为序列与强迫交互**：
  1. 2025 年变体借助获取的管理员密码释放隐藏窃密主体 `/Users/<username>/.helper` 与循环守护脚本 `/Users/<username>/.agent`，并通过 `/Library/LaunchDaemons/com.finder.helper.plist` 实现开机常驻与循环拉起当前非 root 用户上下文执行。
  2. 无论是早期多态 DMG 变体还是转型后的终端脚本变体，核心窃密目标高度一致：全面采集系统画像、钥匙串密码、Chrome/Firefox/Safari 等浏览器 Cookie 与登录数据、信用卡信息、加密货币钱包（含 Binance、TonKeeper）、Telegram 会话、OpenVPN 配置、Apple Notes 及桌面/文档/下载目录中的用户文件，压缩为 `/tmp/out.zip` 外传至 `sivvino[.]com` 等 C2 服务器后清理本地痕迹。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 4 实景（报告原图）：Trend Vision One Workbench 捕获的密码提示捕获、浏览器凭据访问与敏感信息外传联动告警](../../assets/report_screenshots/p1_perm/www-trendmicro-com-a8364513e4_3687fbd8.png)

---

### 真实样本静态逆向与代码对抗特征

* **核心战术抽象**：两份报告串联起 AMOS 跨越两年的**防御规避、执行与凭据访问**演化轨迹——从静态特征对抗（多态哈希 + 字符串混淆）升级为平台安全机制对抗（由 DMG 图形拆盾转向用户主动终端粘贴）。
* **多态哈希与 XOR 字符串混淆演进（Kandji 逆向发现）**：早期版本每次微调构建产出 12 枚不同哈希的 DMG 绕过哈希黑名单；其通用 Mach-O 二进制的 ARM64 切片从仅对部分字符串异或（如密钥 `0x90`）快速迭代为全量隐藏常量区明文，并在运行时通过栈上循环异或解码例程（`_OUTLINED_FUNCTION_1`，在单样本中被调用达 120 次，例如采用 `0x81` 密钥解码伪造报错弹窗指令）动态还原字符串后再移交系统执行。
* **终端脚本反沙箱与常驻架构（Trend Micro 逆向发现）**：转型后的 `/tmp/update` AppleScript 先核查内存与硬件画像排除 QEMU/VMware/KVM 等虚拟化环境，再经本地目录服务验证弹窗套取的管理员密码真伪，随后部署系统级 `LaunchDaemon` 联动隐藏守护脚本实现持久驻留与压缩外传。
* **端侧防御演进启示**：苹果 macOS Sequoia 升级虽显著抬高了未公证 `.dmg` 的攻击门槛，但无法单独覆盖“用户主动在终端粘贴执行”的社工绕过路径；端侧检测必须放弃静态哈希依赖，转向结合结构特征分析、终端剪贴板/命令行异常执行拦截、`/tmp` 脚本与密码弹窗行为关联以及企业级 MDR 持续响应的纵深防御体系。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [An MDR Analysis of the AMOS Stealer Campaign: macOS Sequoia Blocking 'Open Anyway' on DMG Installers & Pivot to Terminal - Trend Micro](https://www.trendmicro.com/tr_tr/research/25/i/an-mdr-analysis-of-the-amos-stealer-campaign.html)
  * [How AMOS macOS Stealer Avoids Hash Detection via 12 Hash-Rotating DMGs & Right-Click Open Prompts - Kandji](https://www.kandji.io/blog/amos-macos-stealer-analysis)
