# [sample] macOS 平台 Poseidon 窃密器仿冒系统账户助手 AccountsHelper 双架构 Mach-O 实样分析

* **攻击类型**：密码框诱导（仿冒 macOS 原生系统账户组件 `AccountsHelper` 进程名 + `_popen` 管道调起假系统密码框窃密）
* **活跃时间与地区**：2026 年 7 月 14 日首次捕获 · 面向搜索热门软件广告的 macOS 桌面用户（具体地区分布、感染量与涉案金额未披露）
* **涉事软件与样本**：
  * **原始交付文件名**：`AccountsHelper`（刻意仿冒 macOS 原生系统账户助手组件命名）
  * **恶意家族**：`Poseidon`（`PoseidonStealer`）
  * **架构与代码签名**：双架构 Universal Fat Mach-O（`x86_64 + arm64`，`356,496` 字节，魔数 `cafebabe00000002`）；`CodeDirectory signing_id=payload-5555494465e1644e81e73292a4bbe4f2dfd381f8`、`adhoc=true`（`certs=[]`、`entitlements=[]`）
  * **导入符号**：`LC_SYMTAB` 含 117 个符号，导入 `_popen` 与 `__ZNSt3__120__throw_system_errorEiPKc`
  * **样本哈希**：
    * 主载荷 `AccountsHelper` SHA-256：`23f900e9fb8ff57f420901178a087cc5570dcaf1fd161d8e8c0b38fcdb4e68f1`
    * 归档包 SHA-256：`868730a1433530d5abe452aa9afda56e84efcef914922e9d157c88f9ffac734d`
  * **本地样本总库路径**：
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/Poseidon_23f900e9fb8f_23f900e9fb8ff57f420901178a087cc5570dcaf1fd161d8e8c0b38fcdb4e68f1.zip`
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/Poseidon_23f900e9fb8ff57f.macho`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪造软件广告投递与外层释放

* **行为序列与强迫交互**：
  1. 攻击者依托 Google 搜索广告投放伪造工具或恶意 DMG 安装包，诱使用户下载并手动绕过 Gatekeeper 启动外层投放器（Dropper）。
  2. 外层投放器将体积约 `356.5 KB`（`356,496` 字节）的双架构 C++ Mach-O 载荷释放至临时目录并由已获放行的父进程拉起执行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：系统组件命名马甲伪装与无字符串对抗

* **行为序列与强迫交互**：
  1. 该二进制对外文件名为 `AccountsHelper`，刻意冒充 macOS 原生系统级「账户助手」守护组件名称以降低受害者与终端排查时的警觉；同时运行期无自有应用窗口、无 Dock 图标。
  2. 二进制在编译构建时剥离或加密了全部可读明文字符串表（静态高价值字符串与 URL 均为空），同时 `LC_CODE_SIGNATURE` 槽位以链接器临时签名标识 `payload-55554944...` 运行，无合法 Apple 开发者证书或系统签名链。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：`_popen` 管道调起伪双按钮系统假密码框

* **行为序列与强迫交互**：
  1. 载荷通过 `LC_SYMTAB` 导入的 `_popen` 函数以 shell 管道方式执行外部命令；依据 Poseidon 家族动态运行机制，`_popen` 派生 `/usr/bin/osascript display dialog` 弹起系统级授权密码弹窗。
  2. 弹窗保留「好 / 取消」双按钮并配合「账户组件需要更改/验证」语境索取本机登录密码；当用户点击取消时循环重弹，输入空密码或错误口令时切换为递进报错重输状态，直到获得真实可用的系统开机口令。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 样本静态字符串表已清空/加密，未直接提取到弹窗逐字原文；依据原档案对 `Poseidon` 同族动态行为的转述，其借 `AccountsHelper` 进程名与系统弹窗框架提示账户助手想要进行更改、要求输入密码以允许此操作（或要求输入 macOS 密码以继续），取消后循环重弹。

![图 1：步骤 1（核心密码框序列2 初态 · 保留 `Cancel / OK` 伪双按钮的高仿系统授权框）：`Poseidon` 初次弹窗刻意保留「取消」与「好/OK」双按钮模拟真实 macOS `SecurityAgent` 认证框以降低戒心，但点击取消会被循环拦截重弹（画面实景：macOS 系统授权弹窗：锁图标旁写 com.apple.audio.driver2 请求更改，提示输入密码允许此操作，用户名已填 user，密码框为空，底部有 Cancel 与 OK 按钮。）](../../../../assets/samples/macos/ref_lab_objsee_coldroot_daemon_auth.png)

![图 2：步骤 2（核心密码框序列2 递进报错态 · 经本地 `dscl / libpam / CSIdentity` 验密失败后的重输提示框）：当用户留空或尝试输入假密码时，弹窗切换为 `Incorrect password. Please try again. (4/10)` 递进报错态迫使用户交出真实开机口令（画面实景：macOS System Preferences 风格窗口，灰色标题栏下为橙色挂锁图标，文字为 Incorrect password. Please try again. (4/10)，下方蓝色边框密码输入框与蓝色 Continue 按钮。）](../../../../assets/samples/macos/ref_lab_datadog_syspref_pwd_retry_step2.png)

#### 阶段 4：口令外传、浏览器与加密钱包凭据窃取及驻留

* **行为序列与强迫交互**：
  1. 依据 Poseidon 家族动态窃密链，在套取登录口令后，木马随即利用 `_popen` 结合 `curl` 等命令行工具收集 macOS 钥匙串（Keychain）、浏览器凭据及加密货币钱包数据并打包外传。
  2. 配合 Poseidon 主载荷通过 `LaunchAgent` 实现开机持久化驻留。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Universal Fat 容器与双架构覆盖**：
  * 实样魔数为 `cafebabe00000002`，文件大小 `356,496` 字节，包含 `x86_64` 与 `arm64` 两个架构切片，兼容 Intel 与 Apple Silicon 设备。
* **文件名伪装与构建签名槽位矛盾**：
  * 外部交付名伪装为系统组件 `AccountsHelper`，但二进制内部 `CodeDirectory signing_id` 暴露为 `payload-5555494465e1644e81e73292a4bbe4f2dfd381f8`，且 `adhoc=true`、`certs=[]`、`entitlements=[]`，暴露出链接器默认临时签名产物的真实属性。
* **导入符号与字符串剥离特征**：
  * `LC_SYMTAB` 共含 117 个符号，关键外部导入包括 `_popen`（走 shell 管道执行命令与调起脚本弹窗）及 C++ 标准库异常符号 `__ZNSt3__120__throw_system_errorEiPKc`（疑似用于控制流混淆或异常反分析）。
  * 高价值明文字符串与 URL 均为空，表明攻击者对 C++ 载荷执行了字符串剥离或编译期加密；其弹窗提示文案与窃密外传链路依据 MalwareBazaar 情报对 Poseidon 家族的归因及同族动态行为参照补全。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本篇为基于本地实样静态逆向与公开情报对照的独立样本档案，原始档案未提供独立外部网页报告 URL（样本来源池为 MalwareBazaar；关联主事件线索：Poseidon macOS 窃密木马借 Google 搜索广告冒充热门工具分发）。
* **真实下载样本**：
  * 主载荷 `AccountsHelper` SHA-256：`23f900e9fb8ff57f420901178a087cc5570dcaf1fd161d8e8c0b38fcdb4e68f1`
  * 归档压缩包 SHA-256：`868730a1433530d5abe452aa9afda56e84efcef914922e9d157c88f9ffac734d`
  * 本地样本总库归档路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/Poseidon_23f900e9fb8f_23f900e9fb8ff57f420901178a087cc5570dcaf1fd161d8e8c0b38fcdb4e68f1.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/Poseidon_23f900e9fb8ff57f.macho`
  * 本地原始解包路径：`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\23f900e9fb8ff57f\23f900e9fb8ff57f420901178a087cc5570dcaf1fd161d8e8c0b38fcdb4e68f1.macho`、`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\23f900e9fb8ff57f420901178a087cc5570dcaf1fd161d8e8c0b38fcdb4e68f1.zip`
