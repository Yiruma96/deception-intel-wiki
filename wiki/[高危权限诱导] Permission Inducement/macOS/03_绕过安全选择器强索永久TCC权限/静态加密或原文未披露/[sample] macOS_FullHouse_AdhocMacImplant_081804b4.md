# [sample] macOS_FullHouse_AdhocMacImplant_081804b4（OSX.FullHouse 2.84 MB 临时签名 macOS 植入体：伪装 GoogleSoftwareUpdate 扩展文件访问与静默外传）

* **攻击类型**：高危权限诱导 · macOS 伪装系统/软件更新组件（`GoogleSoftwareUpdate`）及 TCC 受保护目录过权访问植入体
* **活跃时间与地区**：Objective-See 历史收录在野样本（面向企业 macOS 终端；具体首发日期、地区统计、感染量与涉案金额原文未披露）
* **涉事软件与样本**：
  * **伪装程序名**：`GoogleSoftwareUpdate`（压缩包内路径 `FullHouse/GoogleSoftwareUpdate`，无扩展名 `2,844,608` 字节 `x86_64` Mach-O 可执行文件）
  * **签名与 Entitlements**：Ad-Hoc 临时签名（`signing_id=mac-55554944a71effc0545733dba8202520915c683d`，无第三方开发者证书链 `certs=[]`）；携带 `com.apple.security.get-task-allow`、`com.apple.security.temporary-exception.files.absolute-path.read-only` 与 `com.apple.security.temporary-exception.mach-lookup.global-name`
  * **恶意家族**：`OSX.FullHouse`
  * **样本哈希**：
    * 主载荷 `GoogleSoftwareUpdate` SHA-256：`081804b491c70bfa63ecdbe9fd4618d3570706ad8b71dba13e234069648e5e48`
    * 原始加密归档 `FullHouse.zip` SHA-256：`78fac43e01eb4c2a354a3a7ca82268a4ef6a8da59d3b37e1a2dbfc3fff98f200`
  * **本地样本总库路径**：
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/OSX.FullHouse_081804b491c7_FullHouse.zip`
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/OSX.FullHouse_081804b491c70bfa.bin`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：名称伪装投递

* **行为序列与强迫交互**：
  1. 攻击者将 `2,844,608` 字节的 `x86_64` Mach-O 植入体命名为 `GoogleSoftwareUpdate`（仿冒 Google 官方自动更新器组件名称）进行投递落地，降低企业终端用户及管理员对异常二进制文件的警觉。
  2. 样本为无扩展名独立二进制，未携带真实苹果开发者证书链（`certs=[]`），仅以 Ad-Hoc 临时签名生成 `CodeDirectory` 标识符 `mac-55554944a71effc0545733dba8202520915c683d`。
* **真实诱骗原话 / 界面文案**：原文及本地静态字节均未披露本阶段具体诱骗话术（仅见载荷文件名 `GoogleSoftwareUpdate` 命名伪装；下附同序列软件更新/系统优化诱导链参照）。

![阶段 1 实景（同行为序列界面参照）：Jamf Threat Labs 披露的“Reclaim disk space on your Mac”三步诱导链，展示通过维护/更新类话术引导放行脚本或权限的交互流程](../../../../assets/samples/macos/ref_lab_jamf_reclaim_disk_3step_flow.png)

#### 阶段 2：沙箱例外权限扩展与环境探测

* **行为序列与强迫交互**：
  1. 载荷配置了三项敏感 Entitlements：`com.apple.security.get-task-allow`（允许调试附加）、`com.apple.security.temporary-exception.files.absolute-path.read-only`（绝对路径只读文件沙箱例外）以及 `com.apple.security.temporary-exception.mach-lookup.global-name`（全局 Mach 服务查找例外），以此突破常规沙箱路径与跨进程通信约束。
  2. 进程启动后调用 `_sysctl` 进行主机环境与调试状态探测，并利用 `_dlopen` 动态加载依赖模块、通过 `_OBJC_CLASS_$_NSTask` 派生子进程执行系统命令。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：绕过文件选择器触发目录/全盘访问

* **行为序列与强迫交互**：
  1. 结合同族归档记录与样本静态权限信号，`OSX.FullHouse` 针对企业 macOS 终端的用户文档与敏感目录实施过权访问（不经由系统单文件 Picker 逐项挑选，直接触发或借用全盘/受保护目录访问权枚举文件）。
  2. 静态边界说明：本地 `GoogleSoftwareUpdate` 二进制静态字符串中 `high_value_strings` 与 `urls` 均为空，未直接解析出引导弹窗的逐字文案。
* **真实诱骗原话 / 界面文案**：原文及本地静态字节均未披露本阶段自绘引导页原话（下附同行为序列 macOS TCC 受保护目录访问弹窗参照）。

![阶段 3 实景（同行为序列界面参照）：macOS TCC 弹出访问 Desktop 等受保护目录授权请求（图示为 Darktrace 披露的“TextMate would like to access files in your Desktop folder”弹窗参照）](../../../../assets/samples/macos/ref_lab_darktrace_tcc_folder_prompt.png)

#### 阶段 4：加密通信与窃密驻留

* **行为序列与强迫交互**：
  1. 根据同家族情报记录，`OSX.FullHouse` 作为跨平台窃密与远控植入体，在收集主机与用户文件数据后通过加密通信栈回传控制端（情报曾提及 `PasswordRecipientInfo` / `PasswordBasedMAC` 加密栈规避明文流量检测，但本地二进制静态字节中未见明文通信栈字符串或 C2 端点）。
  2. 本地二进制符号表确认导入 `_ssl_ctx_system_config`，表明其依托系统 TLS 配置建立加密网络回连通道；具体 C2 域名与持久化落盘路径须在动态沙箱中补全观测。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 头与签名信息（本地字节实测）**：
  * 文件 `GoogleSoftwareUpdate` 体积 `2,844,608` 字节，魔数 `cffaedfe07000001`（64 位小端 `x86_64` Mach-O），符号表包含 `3,205` 个符号。
  * `CodeDirectory` 信息：`adhoc = true`、`signing_id = mac-55554944a71effc0545733dba8202520915c683d`，`certs = []`（无真实签名证书链）。
* **Entitlements 沙箱例外声明**：
  * `com.apple.security.get-task-allow`
  * `com.apple.security.temporary-exception.files.absolute-path.read-only`
  * `com.apple.security.temporary-exception.mach-lookup.global-name`
* **关键导入符号（`LC_SYMTAB`）**：
  * `_OBJC_CLASS_$_NSTask`（派生子进程）
  * `_dlopen`（动态加载）
  * `_sysctl`（系统环境/反调试探测）
  * `_ssl_ctx_system_config`（调用系统 TLS 配置进行加密回连）
* **静态可见性边界**：
  * 本地二进制为高度不透明编译载荷，明文业务字符串（`high_value_strings`）与明文 `urls` 均为空数组，未在静态字节层复现 `PasswordBasedMAC` 字符串或 C2 域名。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无（本篇为基于 Objective-See 样本元数据与本地静态逆向重构的单包实证档案，未附外部权威网页报告 URL）
* **真实下载样本**：
  * 来源池：`ObjectiveSee_Local`
  * 主载荷 SHA-256：`081804b491c70bfa63ecdbe9fd4618d3570706ad8b71dba13e234069648e5e48`
  * 归档包 SHA-256：`78fac43e01eb4c2a354a3a7ca82268a4ef6a8da59d3b37e1a2dbfc3fff98f200`
  * 本地样本总库路径：
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/OSX.FullHouse_081804b491c7_FullHouse.zip`
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/OSX.FullHouse_081804b491c70bfa.bin`
  * 本地工作区实样与加密归档（Objective-See，密码 `infect3d`）：
    * [GoogleSoftwareUpdate](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/081804b491c70bfa/GoogleSoftwareUpdate)
    * [FullHouse.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/FullHouse.zip)
