# [事件] InstallCore与SilverInstaller像素级仿冒苹果原生安装向导并提供右键绕过图示捆绑投毒案

* **攻击类型**：macOS 伪造更新与潜在不受欢迎程序（PUP）/ 广告软件捆绑分发（InstallCore、SilverInstaller 假冒 Adobe Flash Player 更新安装器，结合有效 Developer ID 签名与反分析检测规避 Gatekeeper 拦截）
* **活跃时间与地区**：2016 年 1 月 – 2016 年 10 月（主报道披露周期）；关联本地捕获样本捕获于 2024-02-14 · 全球 macOS 用户
* **涉事软件与样本**：
  * **恶意/PUP 家族**：`InstallCore`（2016 年 1 月恐吓软件变种、2016 年 4 月捆绑变种）、`SilverInstaller`（2016 年 10 月高规避变种）
  * **伪装载体**：假冒 `Adobe Flash Player` 更新程序（Fake Flash Player Update / Installer）；关联破解站通用伪装镜像 `application_v1.1.dmg`
  * **捆绑投放的 PUP / 恐吓软件**：`MegaBackup`、`ZipCloud`、`MacKeeper` 等潜在不受欢迎程序（PUP）及恐吓软件（Scareware）
  * **签名与规避机制**：2016 年在野变种普遍使用有效 Apple Developer ID 签名以绕过 Gatekeeper 默认阻断；`SilverInstaller` 具备检测常见安全分析工具与研究环境（anti-analysis）的对抗能力；关联本地 DMG 实样采用临时签名（`adhoc`，`signing_id: AppleApp-55554944921dafde5e6e3433bfff0bff1a247c0b`，无公证与权限声明）
  * **关联本地实样**：`application_v1.1.dmg`（`ViaCrackSite-DMG` 家族，SHA-256：`08ff8a6500d623b062dcef8a2ef6fc141c1871f7a84b42f842d470fee26070c4`，体积 `661,658` 字节；本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/ViaCrackSite-DMG_08ff8a6500d623b0.dmg`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：网页端假冒 Flash 更新弹窗诱骗与镜像投递

* **行为序列与强迫交互**：
  1. 2016 年初起，攻击者与 PUP 分发团伙利用浏览器插件生态漏洞及用户习惯，在网页中弹出假冒的 `Adobe Flash Player` 更新提示，诱导 macOS 用户下载并运行伪造的 Flash 安装包（`InstallCore` 变种于 2016 年 1 月与 4 月集中活跃，`SilverInstaller` 于 2016 年 10 月被 Intego 研究人员捕获）。
  2. Intego 报告指出，即使 macOS 平台在浏览器层面（如 Safari 10.0）默认禁用了 Flash Player、Silverlight、Java 等插件，只要系统中仍装有或用户习惯使用 Flash，就更容易落入假冒 Flash Player 更新骗局。
  3. 在同类破解软件分发链（关联本地实样 `application_v1.1.dmg`，2024-02-14 捕获）中，攻击者亦采用去品牌化的通用版本文件名在破解软件索引站批量投放 `662 KB` 级 DMG 镜像（内含挂载背景图 `has_bg_image=true`），吸引寻找软件或更新的用户下载挂载。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体网页或安装向导逐字话术；Intego 报告仅概述此类站点以「需要更新 Adobe Flash Player」为由诱导下载安装（`"a fake Flash Player update"`）。

#### 阶段 2：利用有效 Developer ID 签名与常态化系统警告消解 Gatekeeper 防线

* **行为序列与强迫交互**：
  1. 2016 年活跃的 `InstallCore` 与 `SilverInstaller` 等 macOS 恶意/PUP 样本普遍使用有效的 Apple Developer ID 进行签名，借此绕过 macOS Gatekeeper 对未签名应用的直接拦截。
  2. 当用户双击运行已下载并带有效 Developer ID 签名的安装器时，Gatekeeper 不会阻止运行，而是仅弹出一条默认提示，告知用户「该应用从互联网下载，请谨慎打开」。由于用户对该常见提示已形成视觉习惯，往往不假思索地点击确认放行。
  3. 即使恶意应用或恶意 Developer ID 随后被举报并由苹果吊销证书，吊销机制也仅能阻止吊销后的新安装尝试，无法阻断已经安装在用户 Mac 上的恶意程序继续运行；恶意软件在签名被上报与吊销之前通常可获得数天至数周的窗口期。
  4. 对于无有效 Developer ID 的关联实样（如 `application_v1.1.dmg` 内层采用的 `adhoc` 临时签名 Mach-O），系统会触发更严格的未公证阻断提示，迫使攻击者依赖挂载窗口引导与社会工程学促使受害者手动放行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段施害方逐字弹窗文案（Intego 仅转述了 macOS Gatekeeper 的默认互联网下载提示机制）。

#### 阶段 3：环境探测、反分析规避与交互式捆绑安装

* **行为序列与强迫交互**：
  1. 2016 年 10 月发现的 `SilverInstaller` 变种在启动安装流程前会执行更隐蔽的规避检测：主动检索系统中是否存在常见的安全分析工具与研究环境特征，一旦命中则改变行为以躲避恶意软件研究人员分析。
  2. 进入安装向导界面后，安装器在完成表面伪装流程的同时，诱导用户一路确认授权并继续安装，借用户授权安装或系统维护的心理预期获取执行上下文。
  3. 关联本地实样 `application_v1.1.dmg` 的内层 Mach-O 二进制在字符串表与符号表中包含 `osascript` 与 `_system` 调用能力，可在运行期通过系统命令行或 AppleScript 弹窗继续索取用户交互或权限确认。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体安装向导逐字文本。

#### 阶段 4：恐吓软件诈钱或批量静默安装流氓软件（PUP）与持续驻留

* **行为序列与强迫交互**：
  1. 在 2016 年 1 月披露的早期 `InstallCore` 战役中，假冒 Flash 更新一旦装入设备，便会展示恐吓软件（Scareware）界面，谎称系统存在多种严重问题，试图通过恐吓手段诱骗受害者付费购买修复服务。
  2. 在 2016 年 4 月披露的后续 `InstallCore` 变种及 10 月的 `SilverInstaller` 战役中，安装器将载荷转向批量植入多款潜在不受欢迎程序（PUP），典型捆绑目标包括 `MegaBackup`、`ZipCloud` 与 `MacKeeper` 等清理、备份类流氓软件。
  3. 由于此类样本在首次安装时往往已凭借未吊销的 Developer ID 绕过 Gatekeeper，后续即使苹果拉黑证书，已植入系统的 PUP 与关联驻留组件仍可继续运行，持续干扰用户设备或诱导付费。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（Intego 报告对 InstallCore 恐吓软件话术的概括）】**
> * 声称受害者 Mac 存在各类系统问题，要求用户支付费用以修复故障（原文：`"used scare tactics to try and get money out of users to fix various system problems"`）。

---

### 真实样本静态逆向与代码对抗特征

* **2016 年 `InstallCore` / `SilverInstaller` 对抗特征（来自 Intego 技术分析）**：
  * **Developer ID 滥用与时间窗对抗**：2016 年报告提及的 macOS 恶意及 PUP 样本普遍采用有效 Apple Developer ID 签名以规避 Gatekeeper 拦截，使系统仅弹出常规的「从互联网下载」警告；在安全厂商举报及苹果吊销对应 Developer ID 前，攻击者可稳定获取数天至数周的感染窗口，且证书吊销不溯及已安装终端。
  * **反沙箱与反分析探测（`SilverInstaller`）**：2016 年 10 月捕获的 `SilverInstaller` 会主动搜索常见恶意软件分析工具与调试检测环境（`"looking for common analysis tools and techniques"`），在检测到分析环境时抑制核心捆绑或恶意行为释放，以逃避人工逆向与自动化沙箱分析。
  * **载荷投递演进**：从早期假 Flash 更新直接诱导恐吓软件付费（Scareware），演进为以定制安装器批量捆绑安装 `MegaBackup`、`ZipCloud`、`MacKeeper` 等商业 PUP/广告软件。
* **关联本地捕获实样静态结构核验（`application_v1.1.dmg`）**：
  * **样本标识**：SHA-256 为 `08ff8a6500d623b062dcef8a2ef6fc141c1871f7a84b42f842d470fee26070c4`，原始交付文件名 `application_v1.1.dmg`，体积 `661,658` 字节（压缩后归档 SHA-256：`e9b168133206febb08a777786ad536e1fb9bf1095e72bc563fe978ab867d238b`）。
  * **容器与压缩对抗**：外层 DMG 容器采用 `UDIF + LZFSE (0x80000008)` 压缩，且文件首 8 字节存在 `fd377a585a000000`（XZ 容器魔数特征），导致常规离线非原生解包器（如未完整支持 LZFSE 的解析链路）返回 `unsupported_compression` 并阻断静态文件系统提取。
  * **解包内层结构与符号特征（解包状态 `decompressed_bytes=3,228,160`）**：
    * DMG 挂载窗口包含背景图像（`has_bg_image=true`），元数据 URL 仅见 Adobe XMP 命名空间（`hxxp://ns[.]adobe[.]com/...`、`hxxp://purl[.]org/...`），未在纯静态明文中暴露外连 C2 地址。
    * 内层包含 3 个 Mach-O 切片（`x86_64` × 2 + `arm64` × 1）。
    * 代码签名状态为临时自签名：`signed=true`、`adhoc=true`、`signing_id=AppleApp-55554944921dafde5e6e3433bfff0bff1a247c0b`、`certs=[]`、`entitlements=[]`（无公证且无权限声明）。
    * `LC_SYMTAB` 导入符号包含 `_system` 与 `__ZNSt3__120__throw_system_errorEiPKc`（符号数 `339/340`），且高价值字符串表与 DMG 字符串表中均出现 `osascript`，具备通过 shell 与 AppleScript 弹窗执行系统命令或诱导用户交互的能力。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [The Year in Mac Security: InstallCore and SilverInstaller Fake Flash Updates](https://www.intego.com/mac-security-blog/the-year-in-mac-security-2016)
* **真实下载样本**：
  * `ViaCrackSite-DMG` 样本 `application_v1.1.dmg`：SHA-256 `08ff8a6500d623b062dcef8a2ef6fc141c1871f7a84b42f842d470fee26070c4`（来源：MalwareBazaar；本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/ViaCrackSite-DMG_08ff8a6500d6_08ff8a6500d623b062dcef8a2ef6fc141c1871f7a84b42f842d470fee26070c4.zip` 与 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/ViaCrackSite-DMG_08ff8a6500d623b0.dmg`）
