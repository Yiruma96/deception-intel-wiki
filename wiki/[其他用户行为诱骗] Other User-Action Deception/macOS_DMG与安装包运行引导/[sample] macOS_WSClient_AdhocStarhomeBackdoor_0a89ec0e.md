# [sample] WSClient（0a89ec0e）冒充 WindowServer 进程与 Google 更新组件动态拉取 JSON 载荷的 macOS 后门样本剖析

* **攻击类型**：高危权限诱导 · macOS 系统图形服务进程伪装（`WindowServer`）与 `LaunchAgents` 持久化远程热更新后门
* **活跃时间与地区**：收录于 Objective-See 在野恶意样本归档（本机分析日期 2026-12-07）· 地区分布与实际感染量未在单包档案中披露
* **涉事软件与样本**：伪装系统进程名 `WindowServer`；恶意家族 `WSClient`；持久化配置 `~/Library/LaunchAgents/GoogleHelperUpdater.plist`（冒充 Google 更新组件）；外联版本化配置模板 `hxxps://files[.]starhome[.]io/downloads/macos/latest_%s[.]json`；原始归档 `WSClient.zip`（归档记录 SHA-256 `66fa20943532934935b1adb66aa77aaafce6eeac851c8440d01107fbf5c6ea9e`）；核心载荷 `WSClient/WindowServer`（Mach-O Universal Fat `x86_64` + `arm64`，`892,120` 字节，无签名证书，SHA-256 `0a89ec0e4fc1e6d8912de2ab492493174918469da02c6173ef26bf588787f595`）；本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/WSClient_0a89ec0e4fc1_WSClient.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/WSClient_0a89ec0e4fc1e6d8.bin`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：系统组件名伪装与双架构载荷投递

* **行为序列与强迫交互**：
  1. 攻击者将核心载荷打包为 `WSClient.zip`，内含可执行文件 `WSClient/WindowServer`（`892,120` 字节），采用 Mach-O Universal Fat（`x86_64` + `arm64`）通用二进制格式以同时适配 Intel 与 Apple Silicon 架构 macOS 设备。
  2. 载荷落盘文件名刻意取为 **`WindowServer`**，直接冒充 macOS 图形合成核心系统进程名，混入系统进程列表以规避普通用户在活动监视器中的异常排查；同时在同系列投放上下文中关联仿冒软件安装器诱骗管理员提权植入守护进程的路径。
* **真实诱骗原话 / 界面文案**：原文及静态实样未披露投递落地页或捆绑安装器的具体诱骗话术。

#### 阶段 2：无主窗静默运行与 LaunchAgents 持久化驻留

* **行为序列与强迫交互**：
  1. 二进制本身无独立前台窗口界面与弹窗字符串，启动后以系统同名进程形态在后台静默运行。
  2. 静态逆向在二进制中提取到 `Library/LaunchAgents/GoogleHelperUpdater[.]plist` 路径串以及成对的 `launchctl` 控制命令字符串：`launchctl unload ~/Library/LaunchAgents/GoogleHelperUpdater[.]plist` 与 `launchctl load ~/Library/LaunchAgents/GoogleHelperUpdater[.]plist`，通过冒充 Google 辅助更新组件的 `LaunchAgents` 配置文件实现用户级重启自启与更新重载。
  3. 需说明的是，旧档案元数据曾标注该样本具备 `Ad-Hoc` 签名（`codesign_id=wsclient`），但本地实测签名段显示 `signed=false`、`signing_id=""`、`entitlements=[]` 且证书链为空，属未签名二进制。
* **真实诱骗原话 / 界面文案**：原文及静态实样未披露本阶段具体界面弹窗文案（进程名 `WindowServer` 与持久化文件名 `GoogleHelperUpdater.plist` 承担后台身份伪装作用）。

![阶段 2 实景（机制参照）：macOS 同类冒充系统守护进程请求管理员授权的弹窗界面参照（图中以 Coldroot 冒充 com.apple.audio.driver2 为例展示系统授权框；本样本二进制静态未提取到独立弹窗文案）](../../assets/samples/macos/ref_lab_objsee_coldroot_daemon_auth.png)

#### 阶段 3：周期性远程 JSON 配置拉取与二阶段载荷热更新

* **行为序列与强迫交互**：
  1. `WindowServer` 进程静态链接完整 `libcurl.4` 网络栈（导入 `_curl_easy_init`、`_curl_easy_setopt`、`_curl_easy_perform`、`_curl_easy_strerror`），配合 `_system` 与 `pthread` 线程及互斥机制在后台持续调度。
  2. 程序按版本号拼接请求模板 `hxxps://files[.]starhome[.]io/downloads/macos/latest_%s[.]json`，向远端拉取最新版本的配置描述与二阶段载荷，将真实恶意功能延迟至云端动态下发。
  3. 静态分析边界说明：二进制仅包含上述 JSON 更新端点模板与 `launchctl` 重载命令，远端 JSON 实际返回的二阶段载荷类型及后续是否弹出系统验证框依赖线上服务端响应，在离线静态分析中不可见。
* **真实诱骗原话 / 界面文案**：原文及静态实样未披露远端 JSON 下发阶段的具体界面文案。

---

### 真实样本静态逆向与代码对抗特征

* **文件结构与双架构特征**：
  * 载荷 `WSClient/WindowServer` 实测体积 `892,120` 字节，文件头魔数为 `cafebabe00000002`，确认为包含 `x86_64` 与 `arm64` 两个架构切片的 Mach-O Universal Fat 二进制。
* **签名与权限特征**：
  * 实测代码签名状态为 `signed=false`、`signing_id=""`、`entitlements=[]`，签名证书列表为空，未包含正式开发者证书或已验证签名标识。
* **关键导入符号与行为字符串**：
  * **HTTP 客户端能力**：静态链接 `libcurl.4`，导入 `_curl_easy_init`、`_curl_easy_setopt`、`_curl_easy_perform`、`_curl_easy_strerror`。
  * **进程与线程控制**：导入 `_system` 与 `pthread` 相关控制符号。
  * **远程热更新 URL 模板**：明文保留 `hxxps://files[.]starhome[.]io/downloads/macos/latest_%s[.]json`。
  * **持久化重载指令与路径**：
    ```text
    Library/LaunchAgents/GoogleHelperUpdater[.]plist
    launchctl unload ~/Library/LaunchAgents/GoogleHelperUpdater[.]plist
    launchctl load ~/Library/LaunchAgents/GoogleHelperUpdater[.]plist
    ```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇源自 Objective-See 归档之本地样本逆向分析；关联主事件档案为 `OSX.VSearch` 假冒影音安装器提权植入守护进程案）
* **真实下载样本**：
  * `WSClient/WindowServer` 核心载荷（SHA-256：`0a89ec0e4fc1e6d8912de2ab492493174918469da02c6173ef26bf588787f595`）：[WSClient_0a89ec0e4fc1e6d8.bin](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/WSClient_0a89ec0e4fc1e6d8.bin) / [WindowServer](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/0a89ec0e4fc1e6d8/WindowServer)
  * `WSClient.zip` 归档包（归档记录 SHA-256：`66fa20943532934935b1adb66aa77aaafce6eeac851c8440d01107fbf5c6ea9e`）：[WSClient_0a89ec0e4fc1_WSClient.zip](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/WSClient_0a89ec0e4fc1_WSClient.zip) / [WSClient.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/WSClient.zip)
