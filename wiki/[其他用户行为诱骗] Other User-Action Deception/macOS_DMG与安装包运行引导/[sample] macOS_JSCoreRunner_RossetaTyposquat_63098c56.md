# [sample] macOS_JSCoreRunner_RossetaTyposquat_63098c56（JSCoreRunner Universal Fat 劫持器：拼写混淆 RossetaInfra 伪装系统组件并模板化劫持浏览器搜索）

* **攻击类型**：高危权限诱导 · macOS 系统组件命名拼写混淆（`RossetaInfra` 仿冒 Apple Rosetta）与无界面浏览器搜索流量劫持
* **活跃时间与地区**：Objective-See 收录在野样本（挂载归属于 `OSX.VSearch` 同类浏览器劫持扩散链；具体首发日期、地区统计、感染量与涉案金额原文未披露）
* **涉事软件与样本**：
  * **载荷文件**：`JSCoreRunner`（`156,544` 字节双架构 Mach-O Universal Fat 二进制，无扩展名）
  * **身份伪装与签名状态**：归档情报标注代码签名标识为拼写混淆的 `RossetaInfra`（漏拼 `t`、双写 `s`，视觉贴近苹果转译层 Rosetta）；本地二进制静态取证 `bin_certs` 与 `signed` 均为空/未签名（`signed=false`、`certs=[]`）
  * **恶意家族**：`OSX.JSCoreRunner`
  * **跳转域名与劫持模板**：`hxxps://themanualfinder[.]com/pxlpkg`、`hxxps://%s/search?utn=%s&q={searchTerms}`、`hxxps://%s/search?utn=%s&q=starttt`、`hxxps://%s/nt?utn=%s`
  * **样本哈希**：
    * 主载荷 SHA-256：`63098c56b112c40522d224caae42b2aa44e5d62205457c1955782776d1915d6c`
    * 原始加密归档 `JSCoreRunner.zip` SHA-256：`33acf49d12ef79692884623903192393fc970ee76063fc7d8a3430fa900115be`
  * **本地样本总库路径**：
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/OSX.JSCoreRunner_63098c56b112_JSCoreRunner.zip`
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/OSX.JSCoreRunner_63098c56b112c405.bin`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装组件投递落地

* **行为序列与强迫交互**：
  1. 样本作为 `156,544` 字节的双架构 Mach-O Universal Fat 劫持载荷，通常借假冒浏览器插件升级、影音安装器或搜索推广落地链路投递至 macOS 终端。
  2. 归档元数据记录其使用 `RossetaInfra` 标识符进行视觉拼写混淆，试图借 Apple 官方 `Rosetta` 系统转译组件名称降低用户与安全排查时的警觉；但本地磁盘单文件字节提取未检出有效签名证书链（`certs=[]`）。
* **真实诱骗原话 / 界面文案**：原文及本地静态字节均未披露本样本前端网页或弹窗诱骗原话（下附同行为序列假冒浏览器核心组件升级诱导界面参照）。

![阶段 1 实景（同行为序列界面参照）：浏览器页面弹出假冒缺失必要系统组件/字体的“System font required”告警，诱导用户下载安装伪装更新包](../../assets/samples/macos/ref_lab_chrome_font_required_lure.png)

#### 阶段 2：无主窗静默运行与系统伪装

* **行为序列与强迫交互**：
  1. 该 Mach-O 二进制链接 `ApplicationServices`、`CoreFoundation`、`IOKit`、`Security` 及 `libcurl` 框架，运行期无常规自绘主窗口或假密码弹窗，直接在后台以系统辅助进程姿态驻留。
  2. 载荷导入 `_posix_spawn`（含 `file_actions_addopen/init/destroy`）及 `_system` 接口，可在后台派生子进程并执行 shell 命令；在同序列系统组件马甲攻击中，此类无主窗潜伏载荷亦常配合高仿 `com.apple.*` 命名弹窗在延迟阶段突袭索要授权或辅助功能控制权。
* **真实诱骗原话 / 界面文案**：原文及本地静态字节均未披露本阶段弹窗原话（下附同行为序列系统组件马甲授权与辅助功能配置界面参照）。

![阶段 2 实景（同行为序列系统授权弹窗参照）：macOS 弹出高仿 `com.apple.*` 组件名系统变更授权框（图示为 Objective-See 披露的 Coldroot `com.apple.audio.driver2 wants to make changes` 界面参照）](../../assets/samples/macos/ref_lab_objsee_coldroot_daemon_auth.png)

![阶段 2 实景（同行为序列辅助功能授权参照）：macOS「Security & Privacy → Privacy → Accessibility」列表中伪装为 `com.apple.audio.driver` 的进程获授电脑控制权界面参照](../../assets/samples/macos/ref_lab_objsee_coldroot_tcc_accessibility.png)

#### 阶段 3：浏览器宿主锁定与搜索查询链劫持

* **行为序列与强迫交互**：
  1. 二进制内置 `'Google/Chrome'` 字符串作为浏览器宿主占位标识，锁定目标浏览器搜索入口。
  2. 通过内置的 URL 重定向模板（`hxxps://%s/search?utn=%s&q={searchTerms}`、`hxxps://%s/search?utn=%s&q=starttt`、`hxxps://%s/nt?utn=%s`），在用户发起搜索或新建标签页请求时注入 `utn` 追踪标识并将查询流量重定向至推广或恶意站点。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：外部载荷拉取

* **行为序列与强迫交互**：
  1. 载荷通过 `libcurl`（`_curl_easy_init`、`_curl_easy_setopt`、`_curl_easy_perform`）向硬编码第三方跳转端点 `hxxps://themanualfinder[.]com/pxlpkg` 发起 HTTP/HTTPS 请求，用于拉取下一阶段配置或扩展载荷包（`pxlpkg`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 架构与链接框架（本地字节实测）**：
  * 文件大小 `156,544` 字节，魔数 `cafebabe00000002`（双架构 Mach-O Universal Fat，支持多架构原生运行）。
  * 链接系统框架：`/System/Library/Frameworks/Security.framework/Versions/A/Security`、`ApplicationServices`、`CoreFoundation`、`IOKit` 与 `libcurl`。
* **关键导入符号**：
  * 网络通信：`_curl_easy_init`、`_curl_easy_setopt`、`_curl_easy_perform`
  * 进程派生与命令执行：`_posix_spawn`（含 `posix_spawn_file_actions_addopen/init/destroy`）、`_system`
* **明文行为字符串与 URL 模板**：
  * 浏览器宿主标识：`'Google/Chrome'`
  * 搜索劫持与追踪模板：
    * `hxxps://%s/search?utn=%s&q={searchTerms}`
    * `hxxps://%s/search?utn=%s&q=starttt`
    * `hxxps://%s/search?utn=%s&q=`
    * `hxxps://%s/nt?utn=%s`
  * 下一阶段载荷端点：`hxxps://themanualfinder[.]com/pxlpkg`
* **签名边界核实**：
  * 归档记录曾标注 `Ad-Hoc 临时签名 (id=RossetaInfra)` 拼写混淆仿冒 Apple Rosetta，但本地字节对二进制提取的 `bin_certs` 与 `signed` 结果均为未签名/空证书数组（`signed=false`、`certs=[]`），无 `LC_CODE_SIGNATURE` 证书链可供静态证实。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无（本篇为基于 Objective-See 样本元数据与本地静态逆向重构的单包实证档案，未附外部权威网页报告 URL）
* **真实下载样本**：
  * 来源池：`ObjectiveSee_Local`
  * 主载荷 SHA-256：`63098c56b112c40522d224caae42b2aa44e5d62205457c1955782776d1915d6c`
  * 归档包 SHA-256：`33acf49d12ef79692884623903192393fc970ee76063fc7d8a3430fa900115be`
  * 本地样本总库路径：
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/OSX.JSCoreRunner_63098c56b112_JSCoreRunner.zip`
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/OSX.JSCoreRunner_63098c56b112c405.bin`
  * 本地工作区实样与加密归档（Objective-See，密码 `infect3d`）：
    * [63098c56b112c40522d224caae42b2aa44e5d62205457c1955782776d1915d6c](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/63098c56b112c405/63098c56b112c40522d224caae42b2aa44e5d62205457c1955782776d1915d6c)
    * [JSCoreRunner.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/JSCoreRunner.zip)
