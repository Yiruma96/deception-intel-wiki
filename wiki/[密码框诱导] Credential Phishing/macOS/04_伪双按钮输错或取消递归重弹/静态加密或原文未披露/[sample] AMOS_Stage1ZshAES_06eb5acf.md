# [sample] AMOS_Stage1ZshAES_06eb5acf（伪装更新日志的 6 分片 AES-128-CTR 内存解密 Zsh 加载器剖析）

* **攻击类型**：密码框诱导（Stage-1 静默投递加载器） · 伪装更新记账脚本 + 6 分片 AES-128-CTR 内存解密释放二阶段假密码框窃密载荷
* **活跃时间与地区**：2026-12-06（MalwareBazaar 捕获） · 面向 macOS 终端用户 · 关联定量指标为单包脚本实样 `3,004` 字节
* **涉事软件与样本**：
  * **伪装载体与家族**：伪装正常客户端更新记账脚本（创建 `$HOME/Library/Caches/update_desdqt/last_check` 状态记录） · 所属家族 `AMOS (AtomicStealer)`
  * **样本名称与格式**：`stage1_06eb5acf1560.zsh` · Zsh Shell 脚本（双 shebang `#!/bin/zsh` 与 `#!/usr/bin/env adz1`）
  * **样本哈希**：SHA-256 `06eb5acf1560bb7ef60a444b67e4cf6d8bd1e1a62dc16acbe2e181418b8a9b25`
  * **关联归档与本地路径**：
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/AMOS_06eb5acf1560_06eb5acf1560bb7ef60a444b67e4cf6d8bd1e1a62dc16acbe2e181418b8a9b25.zip`
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/AMOS_06eb5acf1560bb7e.zsh`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（终端命令行与更新修复引导）

* **行为序列与强迫交互**：
  1. 攻击者面向 macOS 用户通过终端命令行粘贴引导或软件更新修复提示，诱使用户下载或管道执行 `stage1_06eb5acf1560.zsh` 第一阶段加载脚本。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体对外页面话术。

![阶段 1 实景（同序列参考）：面向终端场景的命令行复制与设备密码引导（画面实景：浏览器页面列出“Installation via Terminal command”三步指引，前景深色终端执行 Base64 解码管道命令并叠加“Installer wants to make changes. Enter your password to allow this.”弹窗）](../../../../assets/samples/macos/ref_lab_jamf_dev_terminal_installer.png)

#### 阶段 2：良性更新日志拟态与工具名碎片化隐藏

* **行为序列与强迫交互**：
  1. 脚本文件头包含双 shebang（`#!/bin/zsh` 与混淆行 `#!/usr/bin/env adz1`），顶部以 `# --- update bookkeeping ---` 注释伪装正常软件更新检查流程。
  2. 执行后在本地创建 `$HOME/Library/Caches/update_desdqt` 目录并写入 `last_check` 时间戳，同时在终端输出无害风格的更新状态日志，掩盖恶意加载意图。
  3. 脚本中不直接出现敏感工具名，而是利用字符变量拼接与八进制转义在运行期重建 `md5`、`xxd`、`openssl` 与 `gunzip`。
* **真实诱骗原话 / 界面文案**：

> **【脚本伪装更新日志输出（样本明文提取）】**
> * `"channel: release, last check recorded"`（直译：「通道：正式版，已记录上次检查」）
> * `"state saved"`（直译：「状态已保存」）
> * `"preflight ok"`（直译：「预检通过」）

#### 阶段 3：6 分片 AES-128-CTR 内存解密与二阶段假密码框拉起

* **行为序列与强迫交互**：
  1. 脚本本身不直接绘制任何 GUI 窗口，而是将二阶段窃密载荷切分为 6 个十六进制密文分片，分别伪装成 `_build_tag`、`_license_salt`、`_feature_flags`、`_vendor_ref`、`_schema_id`、`_probe_salt` 六个遥测/配置字段。
  2. 利用 `_flavor`、`_channel`、`_page_size`、`_batch_n` 等字段的长度算术运算动态派生密钥参数，循环调用拼接还原出的 `xxd` 与 `openssl enc -d -aes-128-ctr` 在内存中解密并合并为载荷变量 `$_r`，最终通过 `/bin/zsh -c "$_r"` 在内存中直接执行二阶段载荷。
  3. 依据 AMOS 家族二阶段标准行为链，内存解密后的 Stage-2 载荷随即弹出 `osascript` 原生假系统密码框（冒充 System Preferences 或系统安装验证），保留伪双按钮并在输错或取消时循环重弹，诱骗用户交出本机登录口令。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 本 3,004 字节 Stage-1 脚本自身静默执行、无任何 GUI 弹窗；其解密释放的 Stage-2 密文在静态阶段未直接解出明文，按 AMOS 同家族动态参考为 `osascript` 原生假「System Preferences」密码框索取 macOS 登录密码。

![阶段 3 实景（同序列参考 · 初态）：保留 Cancel 与 OK 伪双按钮的高仿 macOS 系统授权弹窗（画面实景：锁图标旁显示“com.apple.audio.driver2 wants to make changes.”与“Enter your password to allow this.”，用户名已填 user，密码框为空，底部有 Cancel 与 OK 按钮）](../../../../assets/samples/macos/ref_lab_objsee_coldroot_daemon_auth.png)

![阶段 3 实景（同序列参考 · 递进报错态）：本地验密失败后的 System Preferences 风格重输提示框（画面实景：灰色标题栏显示 System Preferences，橙色挂锁图标旁提示“Incorrect password. Please try again. (4/10)”，下方为蓝色边框密码输入框与蓝色 Continue 按钮）](../../../../assets/samples/macos/ref_lab_datadog_syspref_pwd_retry_step2.png)

#### 阶段 4：窃密与外传收割

* **行为序列与强迫交互**：
  1. 内存执行的 Stage-2 载荷按 AMOS 家族典型链路读取 macOS 钥匙串（Keychain）、浏览器凭据与加密货币钱包文件，打包后回传至 C2 服务器。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **脚本基础与伪装目录特征**：实样 `06eb5acf1560bb7ef60a444b67e4cf6d8bd1e1a62dc16acbe2e181418b8a9b25.zsh` 全长 `3,004` 字节，全文本可打印（`printable_ratio=1.0`），静态全文零 `osascript`、`Keychain` 或 C2 域名明文。使用 `_state_dir` 指向 `$HOME/Library/Caches/update_desdqt`、`_stamp` 指向 `$_state_dir/last_check` 伪造更新记录状态。
* **工具名碎片化与八进制混淆**：
  * `v7p6='m'` + `qipn='d5'` → `md5`
  * `uym3b=$(printf '\170\170\144')` → `xxd`
  * `orlh='op'` + `rn34='enssl'` → `openssl`
  * `uh72='gu'` + `tvn4='nzip'` → `gunzip`
* **分片加密与内存执行链**：将 6 段超长十六进制密文串封装于 `_schema_id`、`_feature_flags`、`_build_tag`、`_license_salt`、`_vendor_ref`、`_probe_salt` 变量中，尾部通过 `${uym3b}`、`${v7p6}${qipn}` 等拼接变量名调用 `openssl enc -d -aes-128-ctr` 动态算钥解密，最终经 `/bin/zsh -c "$_r"` 完成无文件落地内存执行。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：暂无新增独立外部网页报告（本篇为在野单包实样逆向剖析，关联母事件：`wiki/[密码框诱导] Credential Phishing/[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发.md`）。
* **真实下载样本**：
  * 来源池：`MalwareBazaar`（捕获日期 `2026-12-06`）
  * 完整 SHA-256：`06eb5acf1560bb7ef60a444b67e4cf6d8bd1e1a62dc16acbe2e181418b8a9b25`
  * 本地归档路径：
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/AMOS_06eb5acf1560_06eb5acf1560bb7ef60a444b67e4cf6d8bd1e1a62dc16acbe2e181418b8a9b25.zip`
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/AMOS_06eb5acf1560bb7e.zsh`
