# [事件] OSX.VSearch借搜索推广伪造影音工具安装器骗取管理员提权植入PrivilegedHelper守护进程案

* **攻击类型**：高危权限诱导 · macOS 恶意安装器系统级 LaunchDaemons / PrivilegedHelperTools 持久化与浏览器搜索锁定/广告注入
* **活跃时间与地区**：2015 年以来持续活跃并延续至 2025 年（Norton 官方清除指南 `DocID: v103225891` 最近更新于 `2025-04-24`）· 波及全球 macOS 用户（官方指南未披露具体定量感染数或涉案金额）
* **涉事软件与样本**：
  * **恶意家族与变种**：`OSX/VSearch`（含 `OSX/VSearch-A`、`OSX/VSearch-B`、`OSX/VSearch-C`、`OSX/VSearch-D` 变种，涉及 Search Protect 浏览器锁定进程）；关联样本家族 `OSX.JSCoreRunner`
  * **持久化进程、特权目录与框架路径**：进程名 `VSearch`；`/Library/Application Support/VSearch`；`/Library/LaunchAgents/com.vsearch.agent.plist`；`/Library/LaunchDaemons/com.vsearch.daemon.plist`；`/Library/LaunchDaemons/com.vsearch.helper.plist`；`/Library/LaunchDaemons/Jack.plist`；`/Library/PrivilegedHelperTools/Jack`；`/System/Library/Frameworks/VSearch.framework`
  * **受影响浏览器**：Safari、Google Chrome、Mozilla Firefox
  * **本地关联实样（`OSX.JSCoreRunner`）**：
    * SHA-256：`63098c56b112c40522d224caae42b2aa44e5d62205457c1955782776d1915d6c`（双架构 Universal Fat Mach-O，魔数 `cafebabe00000002`，体积 `156,544` 字节）
    * 样本元数据命名混淆标识：`RossetaInfra`（归档命名仿冒 Apple Rosetta 系统组件；二进制静态元数据未包含有效签名证书）
    * 样本外联与搜索劫持模板：`https://themanualfinder.com/pxlpkg`、`https://%s/search?utn=%s&q={searchTerms}`、`https://%s/search?utn=%s&q=starttt`、`https://%s/nt?utn=%s`、宿主占位串 `'Google/Chrome'`
    * 样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/OSX.JSCoreRunner_63098c56b112_JSCoreRunner.zip`；`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/OSX.JSCoreRunner_63098c56b112c405.bin`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（推广下载与系统组件命名混淆）

* **行为序列与强迫交互**：
  1. 受害 macOS 用户在网页搜索或第三方下载场景接触并获取被归类为 `OSX/VSearch`（`A/B/C/D` 变种）的广告木马安装包；本地关联样本池中同时收录以 `RossetaInfra` 混淆命名（贴近苹果官方转译层 Rosetta）的 `OSX.JSCoreRunner` 浏览器搜索劫持载荷（`63098c56`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：诱导运行与特权组件植入准备

* **行为序列与强迫交互**：
  1. 恶意程序在受害 Mac 上执行安装流程并向 `/Library/LaunchDaemons`、`/Library/PrivilegedHelperTools` 及 `/System/Library/Frameworks` 等需要管理员权限的系统受保护目录释放文件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：系统级 LaunchDaemons 与 PrivilegedHelperTools 持久化驻留

* **行为序列与强迫交互**：
  1. Norton 官方清除技术文档确认，`OSX/VSearch` 会在系统内创建名为 `VSearch` 的常驻进程（需通过“活动监视器”强制退出 Search Protect 浏览器锁定进程才能开展清理）。
  2. 攻击者在以下系统级与用户级目录写入持久化配置及框架：
     - `/Library/Application Support/VSearch`
     - `/Library/LaunchAgents/com.vsearch.agent.plist`
     - `/Library/LaunchDaemons/com.vsearch.daemon.plist`
     - `/Library/LaunchDaemons/com.vsearch.helper.plist`
     - `/Library/LaunchDaemons/Jack.plist`
     - `/Library/PrivilegedHelperTools/Jack`
     - `/System/Library/Frameworks/VSearch.framework`
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：Search Protect 浏览器锁定、网页超链接篡改与搜索流量劫持

* **行为序列与强迫交互**：
  1. 驻留生效后，`OSX/VSearch` 通过 Search Protect 机制锁定受害者 Safari、Google Chrome 与 Firefox 浏览器的搜索与主页配置（受害者在清理时需重置三个浏览器的全部设置与扩展）。
  2. 广告木马在用户浏览网页时将页面中的特定正常词汇批量转换为广告超链接，并持续弹出商业广告窗口。
  3. 在本地关联的 `OSX.JSCoreRunner` 实测样本（`63098c56`）中，载荷调用 `libcurl` 与 `_posix_spawn`/`_system` 派生进程，以硬编码的 `'Google/Chrome'` 宿主占位配合搜索重写模板向用户查询链注入追踪参数 `utn`，同时从 `https://themanualfinder.com/pxlpkg` 拉取后续载荷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Norton 披露的 `OSX/VSearch` 持久化清单**：
  ```text
  Process: VSearch (Search Protect browser lockdown process)
  /Library/Application Support/VSearch
  /Library/LaunchAgents/com.vsearch.agent.plist
  /Library/LaunchDaemons/com.vsearch.daemon.plist
  /Library/LaunchDaemons/com.vsearch.helper.plist
  /Library/LaunchDaemons/Jack.plist
  /Library/PrivilegedHelperTools/Jack
  /System/Library/Frameworks/VSearch.framework
  ```
* **本地关联样本（`63098c56` / `OSX.JSCoreRunner`）静态二进制特征**：
  * **二进制格式与签名状态**：体积 `156,544` 字节，魔数为 `cafebabe00000002`（双架构 `x86_64` + `arm64` Mach-O Universal Fat）；二进制内部未检出有效代码签名证书链（`certs=[]`），样本元数据中记录的拼写混淆标识为 `RossetaInfra`。
  * **导入系统符号与链接框架**：
    * 导入函数：`_curl_easy_init`、`_curl_easy_setopt`、`_curl_easy_perform`、`_posix_spawn`（配合 `file_actions_addopen`/`init`/`destroy`）、`_system`。
    * 链接框架：`ApplicationServices`、`CoreFoundation`、`IOKit`、`libcurl` 以及 `/System/Library/Frameworks/Security.framework/Versions/A/Security`。
  * **硬编码搜索劫持模板与外联 URL 字符串**：
    ```text
    https://%s/search?utn=%s&q={searchTerms}
    https://%s/search?utn=%s&q=starttt
    https://%s/nt?utn=%s
    https://themanualfinder.com/pxlpkg
    Google/Chrome
    ```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Remove VSearch or OSX/VSearch Search Protect Lockdown Threat on Mac](https://support.norton.com/sp/en/us/home/current/solutions/v103225891)
* **真实下载样本**：
  * 本地关联实样归档（`OSX.JSCoreRunner`）：SHA-256 `63098c56b112c40522d224caae42b2aa44e5d62205457c1955782776d1915d6c`，归档路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/OSX.JSCoreRunner_63098c56b112_JSCoreRunner.zip` 与 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/OSX.JSCoreRunner_63098c56b112c405.bin`
