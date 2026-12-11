# [sample] macOS_AmosStealer_AppleApp_APM_dscl_Loop_DMG_62688cb3（AmosStealer 早期 AppleApp.dmg 借 dscl 本地验密死循环索密与全量钱包窃取实样）

* **攻击类型**：密码框诱导 · 冒充苹果应用 `AppleApp.dmg` 挂载诱导 + `osascript` 假系统升级密码框 + `dscl . authonly` 本地验密循环与多钱包钥匙串窃取
* **活跃时间与地区**：首次捕获日期 2023-10-01 · 地区未披露 · DMG 实测体积 `512,808` 字节，解包后 `1,802,752` 字节（原早期摘要曾记作 1,172 KB），内含 3 个 Mach-O 切片（`x86_64` / `arm64`）
* **涉事软件与样本**：伪装应用名 `AppleApp`（`Info.plist` 中 `CFBundleExecutable = AppleApp`），外层容器 `AppleApp.dmg`；恶意家族 `AmosStealer` / `AMOS (AtomicStealer)`；签名状态：内层 Mach-O 完全未签名（`signed=false`、`adhoc=false`，无证书、无 Entitlements）；情报关联 C2 IP：`91[.]103[.]252[.]213`（注：本地静态解包字符串提取外联 URL 见 `hxxps://imagemagick[.]org`，未直接检出该 IP 明文）；样本 SHA-256：`62688cb34bc81e79047cd2fa4ae437c6800a7cdc729035208895f73b7b893db3`；归档 ZIP SHA-256：`895b4a04167da2f7338c61906bfe6f63a6fe8d070ac33711eb7f20fbed971af6`；本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/AmosStealer_62688cb34bc8_62688cb34bc81e79047cd2fa4ae437c6800a7cdc729035208895f73b7b893db3.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/AmosStealer_62688cb34bc81e79.dmg`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冒充苹果官方名义的 `AppleApp.dmg` 投递

* **行为序列与强迫交互**：
  1. 在 2023-10 早期 `AmosStealer` 分发活动中，攻击者借搜索广告等渠道投递名为 `AppleApp.dmg`（512,808 字节）的磁盘映像，并将内部可执行文件命名为 `AppleApp`，直接冒充苹果官方应用名以降低受害者戒备。
  2. 容器采用早期 `Driver Descriptor Map (DDM : 0)` 与 `Apple_partition_map : 1` 分区布局。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段外部广告或下载落地页的具体文字。

#### 阶段 2：橙红渐变 DMG 背景引导「右键 -> 打开」绕过 Gatekeeper

* **行为序列与强迫交互**：
  1. 受害者双击挂载 `AppleApp.dmg` 后，Finder 显示预设的橙红渐变背景图（`has_bg_image=true`）。
  2. 由于内层 `AppleApp` 三切片（`x86_64` / `arm64`）完全未签名且无公证，直接双击会被 Gatekeeper 拦截；背景图分两步明示“在下方 Setup 图标上右键点击 -> 在右键菜单中点击 Open”，引导用户手动绕过拦截。
* **真实诱骗原话 / 界面文案**：

> **【DMG 挂载背景图引导文案】**
> * `"1 Right Click on the icon below"`（1 在下方图标上右键点击）
> * `"2 Click open"`（2 点击「打开」）

![阶段 2 实景（本机实拍 · 本样本实提 DMG 背景）：橙红渐变背景分左右两栏卡片，左栏提示 "1 Right Click on the icon below" 配 "Setup" 按钮，右栏提示 "2 Click open" 并展示高亮选中 "Open" 的深色 macOS 右键菜单](../../../../assets/samples/macos/62688cb34bc8_dmg_background.png)

#### 阶段 3：`osascript` 假系统升级密码框与 `dscl` 本地验密循环

* **行为序列与强迫交互**：
  1. 程序运行后将签名缺失伪装为系统升级校验需求，调用 `osascript -e` 弹出原生 `display dialog` 密码框，文案起于 `"Required System Upgrade. Please enter passphrase for"`，并附带 `hidden answer` 实现密文掩码输入。
  2. 同序列策略先以保留 `Cancel` / `OK` 的系统授权框样式降低戒心，用户提交口令后立即通过 `dscl . authonly` 在本地校验其是否为真实账户密码；若用户留空、点击取消或输入错误口令，弹窗即切换为递进报错重输提示框并循环重弹，直至拿到真实登录口令。
* **真实诱骗原话 / 界面文案**：

> **【`osascript` 假冒系统升级密码框原话（样本静态解密直出）】**
> * `"Required System Upgrade. Please enter passphrase for..."`（需要系统升级。请输入口令以……）
>
> **【同序列伪双按钮与递进报错界面参考文案】**
> * 初次授权框：`"com.apple.audio.driver2 wants to make changes. Enter your password to allow this."`（com.apple.audio.driver2 想要进行更改。输入您的密码以允许此操作。）
> * 验密失败重输框：`"Incorrect password. Please try again. (4/10)"`（密码不正确。请重试。（4/10））

![阶段 3 实景（本机实拍 · 同序列伪双按钮初态参照）：高仿 macOS 系统授权弹窗，锁图标旁写 "com.apple.audio.driver2 wants to make changes." 与 "Enter your password to allow this."，用户名已填 "user"，底部有 "Cancel" 与 "OK" 按钮](../../../../assets/samples/macos/ref_lab_objsee_coldroot_daemon_auth.png)

![阶段 3 实景（本机实拍 · 同序列递进报错重弹参照）：macOS System Preferences 风格灰色窗口，橙色挂锁图标旁提示 "Incorrect password. Please try again. (4/10)"，下方为蓝色边框密码输入框与蓝色 "Continue" 按钮](../../../../assets/samples/macos/ref_lab_datadog_syspref_pwd_retry_step2.png)

#### 阶段 4：`security` 提取钥匙串、`Finder` 遍历文件与多钱包外传

* **行为序列与强迫交互**：
  1. 载荷导入 `_popen` 与 `_tcc` 符号执行子进程命令及探测 TCC 状态。
  2. 利用 `security 2>&1 > /dev/null find-generic-password -ga 'Chrome'` 提取 Chrome 通用密码及主密码条目（`masterpass-chrome`），并采集 `/Library/Keychains/login.keychain-db`。
  3. 第二段 `osascript` 调用 `Finder` 在用户主目录创建 `~/fg` 暂存路径，按扩展名列表（`txt`、`rtf`、`doc`、`docx`、`xlx`、`key`、`wallet`、`jpg`、`png`、`web3`）批量复制本地敏感文件。
  4. 同步定向窃取 `Google/Chrome/` 浏览器目录、`Electrum`、`Coinomi`、`Exodus`、`Atomic` 加密货币钱包与 `Telegram` 容器数据，打包回传至 C2 服务器（情报记录关联 C2 IP 为 `91[.]103[.]252[.]213`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段界面话术。

---

### 真实样本静态逆向与代码对抗特征

* **DMG 分区与解包元数据**：原始大小 `512,808` 字节，解包后 `1,802,752` 字节；尾部 plist 显示经典 `Driver Descriptor Map (DDM : 0), Apple (Apple_partition_map : 1)` 分区布局；`Info.plist` 中 `CFBundleExecutable = AppleApp`，`has_bg_image = true`。
* **Mach-O 切片与签名**：内含 3 个 Mach-O 切片（`x86_64` / `arm64`），`code_sig = {signed: false, adhoc: false, signing_id: "", entitlements: [], certs: []}`；导入符号包含 `_popen` 与 `_tcc`。
* **解包脚本与命令行静态直出片段**：

```applescript
osascript -e 'display dialog "Required System Upgrade. Please enter passphrase for'
```

```applescript
osascript -e 'set destinationFolderPath to (path to home folder as text) & "fg:"... set extensionsList to {"txt","rtf","doc","docx","xlx","key","wallet","jpg","png","web3"} ... tell application "Finder"'
```

```bash
dscl . authonly
security 2>&1 > /dev/null find-generic-password -ga 'Chrome'
```

* **高价值字符串与目标清单**：`hidden answer`、`/Library/Keychains/login.keychain-db`、`masterpass-chrome`、`Google/Chrome/`、`Electrum`、`Coinomi`、`Exodus`、`Atomic`、`Telegram`、`app-store.js`、`logins.js`；外联字符串提取见 `hxxps://imagemagick[.]org`，情报归档记录 C2 IP 为 `91[.]103[.]252[.]213`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇为基于本地实样静态逆向与情报归档的单包案例分析，未附外部网页报告链接）
* **真实下载样本**：
  * 样本来源池：MalwareBazaar
  * 完整 SHA-256：`62688cb34bc81e79047cd2fa4ae437c6800a7cdc729035208895f73b7b893db3`
  * 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/AmosStealer_62688cb34bc8_62688cb34bc81e79047cd2fa4ae437c6800a7cdc729035208895f73b7b893db3.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/AmosStealer_62688cb34bc81e79.dmg`
