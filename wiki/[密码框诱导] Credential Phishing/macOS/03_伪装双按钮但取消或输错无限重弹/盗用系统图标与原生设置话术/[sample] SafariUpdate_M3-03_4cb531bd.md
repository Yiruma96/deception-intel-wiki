# [sample] SafariUpdate.dmg 借系统齿轮图标假密码框与错误重输循环窃取钥匙串与加密钱包实测逆向（4cb531bd）

* **攻击类型**：密码框诱导 · macOS 假浏览器更新窃密木马（`SafariUpdate Stealer` · 未公证 DMG 右键绕过 Gatekeeper 引导 + `osascript` 盗用系统齿轮图标 `ToolbarAdvanced.icns` 假系统偏好设置密码框 + 本地口令校验与假崩溃善后窃密）
* **活跃时间与地区**：2023 年捕获（归档编号 `M3-03`）· 面向 macOS 终端用户投放（原档案未披露该单包具体感染规模、地区分布及涉案金额）
* **涉事软件与样本**：
  * **恶意家族**：`SafariUpdate Stealer`
  * **伪装应用与投递载体**：`SafariUpdate.dmg`（假冒 Safari 浏览器安全更新；压缩包 `1.61 MB`，UDIF 解压 `2,953,728` 字节 / 约 `2.95 MB`，含 `koly` 尾、自定义 DMG 引导背景图与 `3` 个 Mach-O，未包含 `Info.plist`，无 Apple 开发者公证与有效签名）
  * **伪装弹窗视觉元素**：标题 `"System Preferences"`；图标 `System:Library:CoreServices:CoreTypes.bundle:Contents:Resources:ToolbarAdvanced.icns`（索密阶段）与 `AlertStopIcon.icns`（假崩溃善后阶段）
  * **外传 C2 端点**：`hxxp://194[.]169[.]175[.]117/sendlog`
  * **窃取目标资产**：`/Library/Keychains/login.keychain-db`、`Chrome` 凭据（`security find-generic-password -ga 'Chrome'`）、`MetaMask`、`Exodus`（以及原分析记录的 `Electrum`（`/.electrum/wallets/`）、`Binance Chain Wallet`、`Phantom`、`Trezor Password Manager`、`Exodus Web3`、`TelegramH9` 等钱包与会话数据）
  * **SHA-256**：`4cb531bd83a1ebf4061c98f799cdc2922059aff1a49939d427054a556e89f464`
  * **本地归档路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/SafariUpdate_Stealer_4cb531bd83a1_4cb531bd83a1ebf4061c98f799cdc2922059aff1a49939d427054a556e89f464.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/SafariUpdate_Stealer_4cb531bd83a1ebf4.dmg`（另关联本地落盘实体 `C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\4cb531bd83a1ebf4\4cb531bd83a1ebf4061c98f799cdc2922059aff1a49939d427054a556e89f464.dmg` 与加密归档 `C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\4cb531bd83a1ebf4061c98f799cdc2922059aff1a49939d427054a556e89f464.zip`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：假 Safari 更新 `DMG` 投递与绕过 Gatekeeper 引导

* **行为序列与强迫交互**：
  1. 攻击者以「Safari 浏览器更新」名义向 macOS 用户分发 `SafariUpdate.dmg`（UDIF 解压约 `2.95 MB`，无有效签名与公证）。
  2. 受害者双击挂载磁盘镜像后，DMG 窗口展示自定义紫蓝渐变背景诱导图，以醒目的两步图标指导受害者对载荷执行右键点击并选择「打开」，藉此诱使用户手动绕过 macOS Gatekeeper 对未签名程序的默认拦截，运行内嵌裸 Mach-O/脚本载荷。
* **真实诱骗原话 / 界面文案**：

> **【DMG 挂载窗口背景引导文案】**
> * `"1 STEP RIGHT CLICK"`（第一步：右键点击）
> * `"2 STEP CLICK \"OPEN\""`（第二步：点击“打开”）

![阶段 1 实景（本样本 DMG 实提背景图）：诱导受害者通过右键点击并选择“OPEN”绕过 macOS Gatekeeper 防护以执行未签名更新载荷（画面实景：紫蓝橙波浪渐变背景中央悬浮半透明说明卡，标注“1 STEP RIGHT CLICK”配鼠标图标与“2 STEP CLICK \"OPEN\"”配光标图标）](../../../../assets/samples/macos/4cb531bd83a1_bundle_ui.png)

#### 阶段 2：调用 `osascript` 盗用系统齿轮图标弹出高仿 `System Preferences` 假密码框

* **行为序列与强迫交互**：
  1. 载荷运行后拉起 macOS 原生脚本引擎 `/usr/bin/osascript`，通过 `display dialog` 渲染原生 AppKit 对话框而非自绘窗口，使对话框在控件外观与进程归属上极难被用户肉眼分辨。
  2. 弹窗标题硬编码为 `"System Preferences"`（系统偏好设置），图标直接指向系统目录 `CoreTypes.bundle` 内的齿轮高级设置图标 `ToolbarAdvanced.icns`，谎称 macOS 自身需要访问系统设置；同时设置 `default answer ""`、`with hidden answer` 掩码输入框以及 `giving up after 30`（30 秒超时自动收起）。
  3. 诱骗正文末尾刻意拼接 `13` 个空白字符与 `%s` 占位符，用于在视觉上撑宽对话框并对齐官方系统授权框排版，将受害者的开机管理员密码当作「授予系统设置访问权限」套取到手。
* **真实诱骗原话 / 界面文案**：

> **【`osascript` 假系统密码弹窗逐字原文】**
> * 弹窗标题：`"System Preferences"`
> * 弹窗正文：`"macOS needs to access System settings             %s\nPlease enter your password."`（macOS 需要访问系统设置 %s 请输入您的密码。；注：静态二进制提取脚本中 `%s` 两侧含大段空白字符用于撑宽弹窗排版）

![阶段 2 实景（同序列机制参照 · 伪双按钮系统授权框）：macOS 原生风格假密码框初态参照，保留 Cancel 与 OK 双按钮降低受害者戒心（画面实景：灰色标题栏弹窗左侧为锁形图标，正文显示“com.apple.audio.driver2 wants to make changes.”与“Enter your password to allow this.”，用户名已预填 user，密码框为空，底部含 Cancel 与 OK 按钮）](../../../../assets/samples/macos/ref_lab_objsee_coldroot_daemon_auth.png)

#### 阶段 3：`dscl` 本地口令校验与「密码无效」报错重输

* **行为序列与强迫交互**：
  1. 受害者输入口令并提交后，窃密器调用原生命令 `dscl /Local/Default -authonly` 对所输密码进行本地校验（规避直接读取钥匙串触发系统授权拦截），校验通过后将正确明文口令落盘至 `/password-entered` 与 `/Password`。
  2. 按本样本与同族窃密器行为链路，若受害者尝试留空或输入错误密码，弹窗随即反馈 `"You entered invalid password."` 并重新拉起密码输入，利用用户认为「自己输错了」的心理惯性循环索取直到拿到真实开机口令。
* **真实诱骗原话 / 界面文案**：

> **【口令校验失败重输提示原文】**
> * `"You entered invalid password."`（您输入的密码无效。）

![阶段 3 实景（同序列机制参照 · 报错重输提示框）：口令校验失败后切换为系统偏好设置风格的报错重输框（画面实景：System Preferences 标题栏窗口内显示橙色挂锁图标及“Incorrect password. Please try again. (4/10)”提示，下方为蓝色边框密码输入框与蓝色 Continue 按钮）](../../../../assets/samples/macos/ref_lab_datadog_syspref_pwd_retry_step2.png)

#### 阶段 4：钥匙串与加密钱包收割、外传及 `AlertStopIcon` 假报错善后

* **行为序列与强迫交互**：
  1. 取得有效管理员密码后，木马利用 `std::filesystem` 递归目录遍历与文件复制能力搜刮 `/Library/Keychains/login.keychain-db`、Chrome 主密钥（`security find-generic-password -ga 'Chrome'`）以及加密货币钱包数据（二进制与归档记录涵盖 `MetaMask`、`Exodus`、`Electrum`、`Binance Chain Wallet`、`Phantom`、`Trezor Password Manager`、`Exodus Web3` 及 `TelegramH9` 等），随后通过 `libcurl.4.dylib` 将打包数据外传至 `hxxp://194[.]169[.]175[.]117/sendlog`。
  2. 全部窃密外传完成后，木马再次通过 `osascript` 调用系统红色感叹号图标 `AlertStopIcon.icns` 弹出一条伪装应用报错提示（甚至存在拼写错误 `ocured`），向受害者制造「Safari 更新程序兼容性崩溃」的假象，掩盖此前没有任何浏览器安装进度条的异常并降低用户排查意愿。
* **真实诱骗原话 / 界面文案**：

> **【窃密后假崩溃善后弹窗逐字原文】**
> * 弹窗标题：`"Error"`
> * 弹窗正文：`"Some error ocured while running the application."`（运行应用程序时发生某些错误。）

---

### 真实样本静态逆向与代码对抗特征

1. **DMG 结构与内层 Mach-O 导入特征**：
   * `SafariUpdate.dmg` 压缩体积 `1.61 MB`，UDIF 解压后为 `2,953,728` 字节（`has_bg_image=true`，不含 `Info.plist`），内部含 `3` 个 Mach-O 可执行对象（非完整 `.app` Bundle 结构）。
   * 内层主 Mach-O 为 `x86_64` 架构（`ncmds=38`，`sym_count=1022`），包含 Swift 运行时常量，链接 `AppKit`、`Foundation`、`libobjc` 与 `libcurl.4.dylib`；导入符号包括 `_OBJC_CLASS_$_NSTask` 以及 `std::__fs::filesystem` 的 `recursive_directory_iterator`、`directory_iterator`、`__copy`、`__create_directories`，并检出 `base64UrlEncode` 与 `pthread_mutex` 符号。
2. **提取的明文 `osascript` 弹窗载荷与行为锚点**：
   ```applescript
   osascript -e 'display dialog "macOS needs to access System settings             %s
   Please enter your password." with title "System Preferences" with icon file "System:Library:CoreServices:CoreTypes.bundle:Contents:Resources:ToolbarAdvanced.icns" default answer "" giving up after 30 with hidden answer'
   ```
   ```applescript
   display dialog "Some error ocured while running the application." with title "Error" with icon file "...AlertStopIcon.icns"
   ```
   * 二进制静态与行为命中同时包含 `dscl /Local/Default -authonly`、`/Library/Keychains/login.keychain-db`、`MetaMask`、`Exodus`、`* Wallet` 字符串片段、`TelegramH9` 及外传端点 `hxxp://194[.]169[.]175[.]117/sendlog`。
3. **静态与动态分析边界**：
   * 上述 DMG 自定义引导图、内层 `x86_64` Mach-O 导入符号、两条 `display dialog` 弹窗脚本（含 `System Preferences`、`ToolbarAdvanced.icns`、`hidden answer`、`giving up after 30` 及假报错文案）、`dscl -authonly` 校验与 `login.keychain-db`/`MetaMask`/`Exodus`/`sendlog` 外传端点均由本地解包与二进制取证直接证实。
   * 部分钱包路径在编译期采用了字符串分段拼接混淆以规避静态扫描，因此六大加密钱包的完整逐一枚举清单、`"You entered invalid password."` 的循环重输编排以及 C2 运行期交互细节需结合动态执行与同家族样本行为归档共同确认。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 暂无独立外部网页报道（本篇为在野单包实样逆向剖析，关联母事件：`wiki/[密码框诱导] Credential Phishing/[事件] macOS假浏览器更新DMG借LockedIcon与CSIdentity本地口令校验API绕过dscl监控窃取钥匙串与钱包.md`）。
* **真实下载样本**：
  * **完整 SHA-256**：`4cb531bd83a1ebf4061c98f799cdc2922059aff1a49939d427054a556e89f464`
  * **样本总库路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/SafariUpdate_Stealer_4cb531bd83a1_4cb531bd83a1ebf4061c98f799cdc2922059aff1a49939d427054a556e89f464.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/SafariUpdate_Stealer_4cb531bd83a1ebf4.dmg`
  * **本地落盘实体**：`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\4cb531bd83a1ebf4\4cb531bd83a1ebf4061c98f799cdc2922059aff1a49939d427054a556e89f464.dmg`、`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\4cb531bd83a1ebf4061c98f799cdc2922059aff1a49939d427054a556e89f464.zip`
* **权威网页报告**：无新增外部网页报告（本档案依据既有事件研判归档与本地 DMG 实样解包逆向取证整理）
