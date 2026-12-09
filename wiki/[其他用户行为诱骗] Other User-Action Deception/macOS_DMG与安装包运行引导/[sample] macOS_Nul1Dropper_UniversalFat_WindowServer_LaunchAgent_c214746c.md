# [sample] macOS_Nul1Dropper_UniversalFat_WindowServer_LaunchAgent_c214746c（Nul1Dropper 双架构加载器静默写入 WindowServer 同名 LaunchAgent 与 libcurl 心跳回连实样）

* **攻击类型**：高危权限诱导 · 系统服务马甲（`WindowServer` 同名 `LaunchAgent`）静默自启驻留与原生 `libcurl` C2 加载器
* **活跃时间与地区**：归档记录首次入库时间 2024-01-01 · 面向 Intel（`x86_64`）与 Apple Silicon（`arm64`）全架构 macOS 终端（单包体积 85,238 字节 / 约 83 KB；具体受影响地区、感染规模与涉案金额未在原始样本档案中披露）
* **涉事软件与样本**：
  * 恶意家族与载体：`Nul1Dropper`（`Nul1Dropper.zip` / `Nul1Dropper_mac_arm64`，Universal Fat 双架构无签名 Mach-O）
  * 伪装服务与持久化路径：`%s/Library/LaunchAgents` 下的 `com.apple.windowserver.helper.plist`（冒充 macOS 核心图形服务 `WindowServer` 命名）
  * 签名与框架：无代码签名（`signed=false`）、无证书链及 Entitlements；动态链接 `CoreFoundation` 与 `/usr/lib/libcurl.4.dylib`
  * 探测与回连端点：内置开发期探活模板 `hxxp://127[.]0[.]0[.]1:4444/health` 及动态模板 `hxxps://%s/health`、`hxxps://%s:%d%s`
  * 样本哈希：主载荷 SHA-256 `c214746c74cae8ece8bdaf69aa05da4db6ce013f9e77452d1eed1a002fd9ba00`；原始加密归档 ZIP SHA-256 `aa9b8dcd3f7dd9172adbeecca236f707283fe4d9534eb3f7b3ba879089c8ab5d`
  * 本地样本归档路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/Nul1Dropper_c214746c74ca_Nul1Dropper.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/Nul1Dropper_c214746c74cae8ec.bin`；本地解包留存路径：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\c214746c74cae8ec\Nul1Dropper_mac_arm64`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：双架构无签名载荷投递与反调试初始化

* **行为序列与强迫交互**：
  1. 攻击者投递 85,238 字节的 Universal Fat Mach-O 载荷（同时封装 `x86_64` 与 `arm64` 双架构切片），无任何 Apple 开发者签名或 Entitlements（关联母档案显示该类加载器常依托 `.inetloc` 等本地路径触发绕过 Gatekeeper 实现首次执行）。
  2. 载荷启动后全程无自绘 UI 窗口与交互提示，首先调用 `_ptrace`、`_sysctl`、`_sysctlbyname` 执行反调试与宿主机环境探测，并通过 `@__NSGetExecutablePath` 定位自身文件路径、调用 `@_chmod` 赋予以可执行权限完成自拷贝准备。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体施害方话术（该样本二进制静态字符串中无 UI 弹窗或诱骗文案，属于静默无界面执行载荷）。

#### 阶段 2：冒用 `WindowServer` 系统服务名写入 `LaunchAgent` 驻留

* **行为序列与强迫交互**：
  1. 载荷通过明文格式串 `%s/Library/LaunchAgents` 将内置的 Apple PropertyList 1.0 XML 模板写入当前用户自启目录，生成名为 `com.apple.windowserver.helper.plist` 的启动配置文件，故意冒用 macOS 核心图形服务 `WindowServer` 的系统命名，使用户在登录项或活动监视器核查时误判为官方组件。
  2. 随后调用 `_system` 执行 `launchctl load -w '%s' 2>/dev/null` 立即加载该持久化项；在同类伪装 `com.apple.*` 系统组件的攻击链中，亦常借高仿苹果服务名触发系统授权框以降低用户戒心。
* **真实诱骗原话 / 界面文案**：

> **【系统授权弹窗参照（同行为序列 `com.apple.*` 服务命名伪装参考，非本样本静态输出）】**
> * 伪装系统服务变更请求（Objective-See 同序列实景参照）：`"com.apple.audio.driver2 wants to make changes. Enter your password to allow this."`（com.apple.audio.driver2 想要进行更改。请输入密码以允许此操作。）

![阶段 2 实景（同行为序列系统服务伪装授权参照 · Objective-See Coldroot 授权弹窗）：恶意程序利用高仿 `com.apple.*` 苹果系统组件命名伪装合法系统服务](../../assets/samples/macos/ref_lab_objsee_coldroot_daemon_auth.png)

#### 阶段 3：系统隐私与自启列表中的系统马甲隐蔽驻留（同序列扩展）

* **行为序列与强迫交互**：
  1. 伪装的 `com.apple.*` 服务标识落盘后，能够混杂在系统原生服务与登录项列表中长期潜伏。
  2. 在同类设备控制与防撤权扩展序列中，一旦带有 `com.apple.*` 伪装名的进程进一步获授「隐私与安全性 → 辅助功能（Accessibility）」权限，即可在后台操控系统设置界面并阻止用户撤权或卸载（注：本实样二进制明文主要覆盖 `LaunchAgent` 驻留与 C2 探活，辅助功能面板属同序列行为参照）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体施害方话术（系统设置页展示文案为 macOS 原生界面元素）。

![阶段 3 实景（同行为序列隐私面板伪装驻留参照 · Security & Privacy → Accessibility）：高仿 `com.apple.*` 标识在隐私授权列表中极具迷惑性](../../assets/samples/macos/ref_lab_objsee_coldroot_tcc_accessibility.png)

#### 阶段 4：原生 `libcurl` C2 健康探测与二阶段载荷拉取

* **行为序列与强迫交互**：
  1. 载荷静态链接 `/usr/lib/libcurl.4.dylib` 并导入 `_curl_easy_init`、`_curl_easy_setopt`、`_curl_easy_perform`、`_curl_easy_getinfo`、`_curl_easy_cleanup` 全套网络原语。
  2. 明文硬编码开发测试用本地地址 `hxxp://127[.]0[.]0[.]1:4444/health` 以及动态 URL 模板 `hxxps://%s/health`、`hxxps://%s:%d%s`，周期性向控制端发起 HTTPS 心跳检查、汇报上线状态并拉取后续二阶段载荷（实际部署的远控域名与二阶段窃密模块需在动态运行期抓包确认）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Universal Fat 双架构容器与无签名特征**：
  * 本地留存 `Nul1Dropper_mac_arm64` 实测 `85,238` 字节，SHA-256 为 `c214746c74cae8ece8bdaf69aa05da4db6ce013f9e77452d1eed1a002fd9ba00`。
  * 文件头魔数 `cafebabe00000002`（Universal Fat Mach-O，含 `x86_64` 与 `arm64` 2 个架构切片，`ncmds=18`，`sym_count=52`），完全未签名（`signed=false`，无证书链及 Entitlements）。
* **持久化、反调试与 C2 关键符号/明文**：
  * 链接框架：`CoreFoundation`、`/usr/lib/libcurl.4.dylib`。
  * 关键导入符号：`@__NSGetExecutablePath`、`@_chmod`、`_ptrace`、`_sysctl`、`_sysctlbyname`、`_system`、`_curl_easy_init`、`_curl_easy_setopt`、`_curl_easy_perform`、`_curl_easy_getinfo`、`_curl_easy_cleanup`。
  * 持久化与网络明文字符串：
    * 路径与配置：`%s/Library/LaunchAgents`、`com.apple.windowserver.helper.plist`（内含 Apple PropertyList 1.0 XML 模板）
    * 自启加载命令：`launchctl load -w '%s' 2>/dev/null`
    * 健康探测与 C2 模板：`hxxp://127[.]0[.]0[.]1:4444/health`、`hxxps://%s/health`、`hxxps://%s:%d%s`
* **静态边界诚实说明**：
  * 该样本伪装发生在服务命名与自启配置层面，二进制内部未包含 UI 弹窗或 TCC 提示文本；部分静态字符串扫描仅直接列出 `Library/LaunchAgents` 与 `launchctl load -w '%s' 2>/dev/null`，而 `com.apple.windowserver.helper.plist` 的完整 XML 模板及具体远控域名/二阶段载荷归属分别对应档案包内静态分析记录与动态运行期边界。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 原档案未附独立外部网页报告链接（本篇依据 Objective-See 样本归档元数据与本地实样静态逆向整理；关联事件参考 `[事件] CVE-2021-30853恶意inetloc互联网位置书签指向本地file路径诱导访达双击零警告绕过Gatekeeper案`）。
* **真实下载样本**：
  * 来源池：`local_objective_see`（原始归档 `Nul1Dropper.zip`，首次归档 `2024-01-01`）
  * 完整 SHA-256（主载荷）：`c214746c74cae8ece8bdaf69aa05da4db6ce013f9e77452d1eed1a002fd9ba00`
  * 原始加密归档 ZIP SHA-256：`aa9b8dcd3f7dd9172adbeecca236f707283fe4d9534eb3f7b3ba879089c8ab5d`
  * 本地 `样本总库_All_Samples` 路径：
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/Nul1Dropper_c214746c74ca_Nul1Dropper.zip`
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/Nul1Dropper_c214746c74cae8ec.bin`
  * 本地辅助留存路径：
    * [Nul1Dropper_mac_arm64](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/c214746c74cae8ec/Nul1Dropper_mac_arm64)
    * [Nul1Dropper.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/Nul1Dropper.zip)
