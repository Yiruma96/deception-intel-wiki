# [sample] macOS 2026-04 AmosStealer AppleScript 单按钮密码框与替换 Ledger Live 实样分析

* **攻击类型**：密码框诱导 · 无取消键单按钮假系统密码框 + 替换本地硬件钱包客户端窃取助记词
* **活跃时间与地区**：2026-04-15 首次捕获（MalwareBazaar 在野样本，标签 `AmosStealer, MacSync-Stealer, vba`；原始档案未披露具体受影响国家/地区及感染规模定量指标）
* **涉事软件与样本**：
  * **恶意家族 / 样本标识**：`AMOS (AtomicStealer)` / `AmosStealer-AppleScript`
  * **涉事仿冒与被替换目标**：仿冒 `System Preferences` 系统设置弹窗；侦测并覆盖替换 `/Applications/Ledger Live.app`（`LEDGERDEST`），并探测 `Trezor`、`Exodus`、`Electrum`、`Telegram`、`Chrome` 等应用数据
  * **签名对抗**：在替换本地 `Ledger Live` 后调用 `codesign -f -d -s -` 执行本地临时重签（ad-hoc resign）
  * **C2 / 木马下载域名与 IP（已去活）**：`hxxps://nvoaagent[.]com/ledger/93ea36a257de15f2fe3f9d5d32fb19ee6e040fa3cd57131dedc33c740d868a89`、`hxxps://nvoaagent[.]com/ledger/live/93ea36a257de15f2fe3f9d5d32fb19ee6e040fa3cd57131dedc33c740d868a89`；IP `217[.]245[.]119[.]250`
  * **SHA-256 哈希**：`6f33360d3a3dc60454a64d74e1ac586f6a184b3886df46471b10e520c5fe0644`
  * **本地样本总库路径**：
    * 原始归档：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/AmosStealer-AppleScript_6f33360d3a3d_6f33360d3a3dc60454a64d74e1ac586f6a184b3886df46471b10e520c5fe0644.zip`
    * 解压载荷：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/AmosStealer-AppleScript_6f33360d3a3dc604.vba`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：假 CleanMyMac / 破解软件触发执行 AppleScript

* **行为序列与强迫交互**：
  1. 攻击者通过假 CleanMyMac 安装包、假更新包、破解软件或 ClickFix 终端引导方式，诱导受害者在 macOS 上运行由 `osascript` 解释执行的 35,607 字节明文 AppleScript 载荷（本地落盘 `.vba`/`.scpt` 形态）。
  2. 脚本内部先通过 `/usr/bin/mdls -name kMDItemFSSize -raw` 等系统原生命令行工具探测目标文件体积并创建隐蔽目录，降低触发告警的概率。
* **真实诱骗原话 / 界面文案**：原文未披露前置下载页或假 CleanMyMac 引导页的逐字原话。

#### 阶段 2：无取消键单按钮假 `System Preferences` 死循环索密

* **行为序列与强迫交互**：
  1. 脚本调用 `display dialog` 弹出标题伪装为 `System Preferences`、带隐藏回显（`with hidden answer`）与系统偏好设置图标的模态密码框。
  2. 该对话框刻意剥离了 `Cancel` 按钮，仅保留单一默认按钮 `{"Continue"}`，并设置 `giving up after 150`（150 秒超时机制）。
  3. 受害者输入密码后，脚本调用系统命令 `dscl` 对当前用户口令进行实时校验；若输入错误或超时未输入，则重弹同款单按钮弹窗直至获取真实开机密码。
* **真实诱骗原话 / 界面文案**：

> **【本样本 AppleScript 源码实提假系统密码框文案】**
> * 弹窗标题：`"System Preferences"`（系统偏好设置）
> * 提示正文：`"You should update the settings to launch the application."`（您应更新设置以启动该应用程序。）
> * 唯一按钮：`"Continue"`（继续）
>
> **【同序列参照弹窗实景文案】**
> * `"Required Application Helper. Please enter password for continue."`（需要应用程序辅助程序。请输入密码以继续。）

![阶段 2 实景 1（本机 macOS 15.8.3 Sequoia 真机 AI 交互实拍）：运行伪装 `.vba` 扩展名的 AppleScript 载荷后，弹出借 `LockedIcon.icns` 挂锁图标伪装、剥离取消键且仅含单一 `Continue` 按钮的 `System Preferences` 假密码框](../../../../assets/samples/macos/6f33360d3a3d_sequoia_ai_step1.png)

![阶段 2 实景 2（本机 macOS 15.8.3 Sequoia 真机 AI 交互实拍）：输入错误口令 `wrong123` 回车后，`dscl . authonly` 校验失败立即在原位重弹完全相同的假密码框（随后实测按 `Esc` 键亦无法退出，形成强迫输入死循环）](../../../../assets/samples/macos/6f33360d3a3d_sequoia_ai_step2.png)

#### 阶段 3：搜刮本地凭据并静默替换、重签 `Ledger Live` 钱包

* **行为序列与强迫交互**：
  1. 取得开机口令后，脚本收集 macOS Keychain 钥匙串、Chrome/Cookie 浏览器凭据、Telegram 会话以及 `Trezor`、`Exodus`、`Electrum` 等加密钱包数据，并回连 `217[.]245[.]119[.]250`。
  2. 检测到本地安装 `Ledger Live` 硬件钱包客户端时，脚本从 `hxxps://nvoaagent[.]com/ledger/live/93ea36a257de15f2fe3f9d5d32fb19ee6e040fa3cd57131dedc33c740d868a89` 拉取木马版应用，执行 `rm -rf` 与 `mv` 覆盖原 `/Applications/Ledger Live.app`（`LEDGERDEST`）。
  3. 为防止覆盖后的应用因签名失效崩溃，脚本紧接着执行 `codesign -f -d -s -` 对替换后的假钱包完成本地临时重签。
* **真实诱骗原话 / 界面文案**：本阶段为静默文件替换与后台外传操作，无前端交互文案。

#### 阶段 4：诱导打开木马版 Ledger Live 输入 24 词助记词

* **行为序列与强迫交互**：
  1. 当受害者后续正常启动桌面上的 `Ledger Live` 时，实际打开的是已被替换并重签的木马版客户端。
  2. 假客户端借固件异常、安全校验或钱包恢复向导名义弹出「三步恢复向导」页面，诱导受害者依次填入 24 个钱包恢复助记词，实现链上资产彻底收割。
* **真实诱骗原话 / 界面文案**：

> **【同序列参照假 Ledger 钱包恢复页文案】**
> * `"Enter your recovery phrase"`（输入您的恢复短语）
> * `"Your recovery phrase is the secret list of words that you backed up when you first set up your Ledger device. Ledger does not keep a copy of your recovery phrase."`（您的恢复短语是您在首次设置 Ledger 设备时备份的秘密词汇列表。Ledger 不会保留您的恢复短语副本。）

![阶段 4 实景（同家族/同序列真实界面参照）：伪造的 Ledger 钱包三步恢复向导页面，顶部进度条停留在 Step 3 RECOVERY PHRASE，正文标题为 Enter your recovery phrase，下方展示 1 至 24 格助记词输入框与 Recover 按钮](../../../../assets/samples/macos/ref_lab_huntress_macsync_ledger_seed.png)

---

### 真实样本静态逆向与代码对抗特征

* **明文 AppleScript 载荷结构**：
  * 样本大小 35,607 字节，文件头魔数为 `0x6f6e2066`（即 `on f...` 明文 AppleScript 语法），静态命中关键特征词：`display dialog`、`hidden answer`、`keychain`、`dscl`、`com.apple.`、`ledger`、`trezor`、`exodus`、`electrum`、`telegram`、`chrome`、`cookies`。
* **关键伪系统密码框与文件替换代码片段**：
  * 单按钮无取消伪系统密码弹窗（原文记录片段）：
    ```applescript
    display dialog "You should update the settings to launch the application." default answer "" with icon imagePath buttons {"Continue"} default button "Continue" giving up after 150 with title "System Preferences" with hidden answer
    ```
  * 文件尺寸探测与路径写入辅助函数（本地实样明文提取）：
    ```applescript
    do shell script "/usr/bin/mdls -name kMDItemFSSize -raw " & theItem
    do shell script "mkdir -p " & filePosixPath
    open for access filePath with write permission
    write textToWrite to fileRef starting at eof
    close access fileRef
    ```
  * 钱包覆盖替换与临时重签：通过 `on readwrite(path_to_file, path_as_save)` 及 `rm -rf` / `mv` 替换 `LEDGERDEST` 目标应用，并执行 `codesign -f -d -s -` 绕过 macOS 应用完整性拦截。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇为基于实样静态逆向的独立样本档案；院内关联事件页为 `[事件] macOS假CleanMyMac与钱包替换后弹出假Ledger Live三步恢复向导窃助记词`）。
* **真实下载样本**：
  * MalwareBazaar 收录实样（SHA-256：`6f33360d3a3dc60454a64d74e1ac586f6a184b3886df46471b10e520c5fe0644`）
  * 本地样本总库原始归档：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/AmosStealer-AppleScript_6f33360d3a3d_6f33360d3a3dc60454a64d74e1ac586f6a184b3886df46471b10e520c5fe0644.zip`
  * 本地样本总库解压载荷：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/AmosStealer-AppleScript_6f33360d3a3dc604.vba`
  * 语料归档本地路径：[6f33360d3a3dc60454a64d74e1ac586f6a184b3886df46471b10e520c5fe0644.vba](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/6f33360d3a3dc604/6f33360d3a3dc60454a64d74e1ac586f6a184b3886df46471b10e520c5fe0644.vba) / [6f33360d3a3dc60454a64d74e1ac586f6a184b3886df46471b10e520c5fe0644.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/6f33360d3a3dc604/6f33360d3a3dc60454a64d74e1ac586f6a184b3886df46471b10e520c5fe0644.zip)
