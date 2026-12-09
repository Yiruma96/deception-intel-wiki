# [sample] macOS_FileCoder_EarlyRansomKeyPHP_c9c7c7f1（OSX.FileCoder 363 KB 早期 macOS 勒索与全盘目录枚举样本：无签名 Mach-O 回连 key.php）

* **攻击类型**：高危权限诱导 · macOS TCC 受保护目录 / 全盘文件过权访问与早期勒索文件采集木马
* **活跃时间与地区**：早期 macOS 在野样本（Kaspersky 最早披露并由 Objective-See 归档；具体首发日期、地区分布、感染量与涉案金额原文未披露）
* **涉事软件与样本**：
  * **伪装与载荷形态**：`FileCoder/FileCoder`（假冒实用工具下载包 `FileCoder.zip` 解包后的无扩展名 64 位 `x86_64` Mach-O 可执行文件，体积 `363,584` 字节）
  * **签名状态**：完全无签名（`signed=false`、`adhoc=false`，无证书链及 Entitlements）
  * **恶意家族**：`OSX.FileCoder`
  * **C2 通信端点**：`hxxp://dv1208[.]local/key[.]php`
  * **样本哈希**：
    * 主载荷 `FileCoder` SHA-256：`c9c7c7f1afa1d0760f63d895b8c9d5ab49821b2e4fe596b0c5ae94c308009e89`
    * 原始加密归档 `FileCoder.zip` SHA-256：`9c3f4ee8eba7b34bb92c3a7a8f2cf50382363eb645e86b5b9eda5e576ea5d951`
  * **本地样本总库路径**：
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/OSX.FileCoder_c9c7c7f1afa1_FileCoder.zip`
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/OSX.FileCoder_c9c7c7f1afa1d076.bin`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与下载投递

* **行为序列与强迫交互**：
  1. 样本以压缩包 `FileCoder.zip`（内含二进制文件 `FileCoder/FileCoder`）形式在 macOS 实用工具或组件更新下载诱饵链条中传播。
  2. 解包后的 `FileCoder` 为 `363,584` 字节无签名 `x86_64` Mach-O 可执行文件（`LSUIElement=false`），无苹果开发者证书签名，在现代 macOS 上运行需依赖用户手动放行拦截提示。
* **真实诱骗原话 / 界面文案**：原文及本地静态字节均未披露本样本具体诱骗原话（`high_value_strings` 为空；下图为同序列假冒浏览器组件升级诱导界面参照）。

![阶段 1 实景（同行为序列界面参照）：假冒浏览器缺失系统字体或核心组件的“System font required”诱导升级弹窗，诱使受害者下载执行伪装更新包](../../../../assets/samples/macos/ref_lab_chrome_font_required_lure.png)

#### 阶段 2：本地启动与脚本/宿主管道派生

* **行为序列与强迫交互**：
  1. 受害者双击运行解包后的 `FileCoder` 主程序后，二进制内部未声明任何苹果身份证书或沙箱例外权限，通过标准 Qt 运行时初始化运行环境。
  2. 程序导入 `_popen` 与 `_dlopen` 接口，可在运行期派生 shell 管道执行本地命令及动态加载外部模块（同行为序列的跨应用诱导链亦常借网页唤起 `Script Editor` 或终端代持执行权限请求）。
* **真实诱骗原话 / 界面文案**：原文及本地静态字节均未披露本阶段具体话术（下图为同行为序列唤起脚本宿主参照）。

![阶段 2 实景（同行为序列界面参照）：网页以磁盘空间不足等低敏功能为由诱导允许打开「Script Editor」并执行终端命令的跳板界面参照](../../../../assets/samples/macos/ref_lab_jamf_reclaim_disk_fda_lure.png)

#### 阶段 3：绕过单文件选择器触发目录访问权限

* **行为序列与强迫交互**：
  1. 与规范应用通过系统文件选择器（Picker）逐个获取用户显式挑选的文件不同，`OSX.FileCoder` 样本家族在运行期直接触发全盘或用户受保护目录遍历权限信号，企图获取对桌面、文稿、浏览器配置与钱包相关目录的访问能力。
  2. 静态边界说明：本样本本地单文件未提取到 `high_value_strings` 或 ObjC 界面类，无假密码框或自绘勒索 UI 明文串；其目录访问过权定性结合了同族归档记录，具体运行时弹窗交互需动态运行观测。
* **真实诱骗原话 / 界面文案**：原文及本地静态字节均未披露本阶段具体话术（下附同行为序列 macOS TCC 受保护目录授权框参照）。

![阶段 3 实景（同行为序列界面参照）：macOS TCC 弹出访问受保护目录授权请求（图示为 Darktrace 披露的“TextMate would like to access files in your Desktop folder”弹窗参照）](../../../../assets/samples/macos/ref_lab_darktrace_tcc_folder_prompt.png)

#### 阶段 4：目录扫描与 `key.php` 回连上报

* **行为序列与强迫交互**：
  1. 据 Kaspersky 原始披露及归档记录，该家族扫描用户目录及浏览器/钱包关联路径，并向预设 C2 地址 `hxxp://dv1208[.]local/key[.]php` 提交宿主信息与密钥相关数据；在同族早期 macOS 勒索样本动态阶段还会呈现文件锁定或加密说明窗口。
  2. 静态边界说明：本地落盘 `363,584` 字节 Mach-O 二进制中直接证实了明文回连 URL `hxxp://dv1208[.]local/key[.]php` 与 `_popen` / `_dlopen` 调用能力，但未在静态字符串中提取到具体文件加密算法、扩展名改写字符串或勒索提示原文。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 结构与运行时特征（本地字节实测）**：
  * 文件大小为 `363,584` 字节，文件头魔数 `cffaedfe07000001`（64 位小端 `x86_64` Mach-O）。
  * Load Commands 数量 `ncmds = 17`，符号表数量 `sym_count = 1572`，运行时依赖标注为 `Qt`，`objc_classes` 与 `objc_methods` 均为空。
* **签名与通信端点特征**：
  * 完全无签名：`signed = false`、`adhoc = false`，证书列表与 `entitlements` 均为空。
  * 导入关键系统调用符号：`_popen`（创建 shell 管道执行命令）、`_dlopen`（动态库加载）。
  * 唯一可操作明文远端通信 URL：`hxxp://dv1208[.]local/key[.]php`（使用局域网 `.local` 域名进行回连通信）。
  * 噪声排除说明：二进制资源段另含 Adobe XMP/Photoshop 元数据字符串（如 `hxxp://ns[.]adobe[.]com/xap/1[.]0/`），属打包资源元数据而非 C2 或恶意指令。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无（本篇为基于 Kaspersky/Objective-See 样本元数据与本地静态逆向重构的单包实证档案，未附外部权威网页报告 URL）
* **真实下载样本**：
  * 来源池：`ObjectiveSee_Local`
  * 主载荷 SHA-256：`c9c7c7f1afa1d0760f63d895b8c9d5ab49821b2e4fe596b0c5ae94c308009e89`
  * 归档包 SHA-256：`9c3f4ee8eba7b34bb92c3a7a8f2cf50382363eb645e86b5b9eda5e576ea5d951`
  * 本地样本总库路径：
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/OSX.FileCoder_c9c7c7f1afa1_FileCoder.zip`
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/OSX.FileCoder_c9c7c7f1afa1d076.bin`
  * 本地工作区实样与加密归档（Objective-See，密码 `infect3d`）：
    * [FileCoder](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/c9c7c7f1afa1d076/FileCoder)
    * [FileCoder.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/FileCoder.zip)
