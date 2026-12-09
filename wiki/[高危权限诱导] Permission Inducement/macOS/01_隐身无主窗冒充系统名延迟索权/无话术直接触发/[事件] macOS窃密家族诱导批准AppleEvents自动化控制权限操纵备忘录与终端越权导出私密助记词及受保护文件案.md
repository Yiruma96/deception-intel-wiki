# [事件] macOS窃密家族诱导批准AppleEvents自动化控制权限操纵备忘录与终端越权导出私密助记词及受保护文件案

* **攻击类型**：高危权限诱导 · macOS TCC 自动化控制权限（`kTCCServiceAppleEvents`）滥用 + `osascript` / JXA 无文件执行链 + 备忘录（`Notes` / `notes.sqlite`）与桌面加密钱包 Electron 资源包（`app.asar`）篡改窃密
* **活跃时间与地区**：2020–2026 年持续演进（包含 HackTricks 汇总的 2020–2024 年多项 macOS TCC 绕过研究、2025–2026 年 Nebulock 对 `DigitStealer` 的行为猎捕分析及本地归档 `NightPaw` 样本） · 全球 macOS 企业终端与 Web3 加密资产用户 · 具体发案量与涉案金额未在给定信源中披露
* **涉事软件与样本**：
  * **涉事恶意家族与研究对象**：`DigitStealer`（多阶段模块化 macOS 窃密木马，通过 DMG 与 `curl | osascript` 投递）、`NightPaw`（73,360 字节 ad-hoc 签名 `x86_64` Mach-O，`signing_id=nightpaw-55554944bc33838a92403baf8d0de86a77760c5e`）
  * **被滥用/靶向系统与第三方应用**：`Notes.app`（`notes.sqlite`）、`iTerm`、`Terminal.app`、`Finder`、`System Events`、浏览器凭据库、macOS 钥匙串（`security find-generic-password`）、桌面加密钱包 `Ledger Live`、`Electrum`、`Exodus`（Electron `app.asar` / `app.json`）
  * **关键系统权限与命令组件**：`kTCCServiceAppleEvents`（Automation 自动化控制权限）、`tccutil reset All`、`osascript` / JXA、`screencapture`（`-c` / `-pd` / `-R` / `-x -t png -C`）、`~/Library/LaunchAgents`、DNS `TXT` 记录与 `curl` / `wget` / `nc`
  * **本地归档样本哈希与路径**：
    * 主载荷 SHA-256：`d64e2688344c685c4156819156bdb15630d1168314b21c919eee5540b1beb54a`（`NightPaw`，本地样本：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/NightPaw_d64e2688344c685c.bin`；原始归档：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/NightPaw_d64e2688344c_NightPaw.zip`，归档 SHA-256：`0014ef3edb8e23d9e1a6fd0386ee88f35a57c9b06830ed488c29b4c13d0c5013`）

---

### 攻击链路完整还原

#### 阶段 1：接触、DMG 投递与环境探测/TCC 状态重置

* **行为序列与强迫交互**：
  1. **DMG 投递与内存无文件链启动**：以 `DigitStealer` 为代表的现代 macOS 窃密家族依赖用户手动挂载来源不明的 DMG 镜像，随后拉起脱离常规会议或自动化软件路径的 `curl → bash → osascript` 或 `curl | osascript` 执行链（AppleScript / JXA），尽量减少磁盘静态落地痕迹。
  2. **分析环境规避与 TCC 重置**：在执行窃密前，木马先通过 `sysctl` 查询 Apple Silicon 硬件特性（`hw.optional.arm.FEAT_BTI`、`FEAT_SSBS`）以及执行 `defaults read NSGlobalDomain AppleLocale` 检查系统区域设置以规避沙箱和研究环境；部分变体还会在普通用户上下文中异常执行 `tccutil reset All` 重置全量 TCC 授权记录，为后续重新诱导授权或接管控制创造条件。
  3. **名称伪装与 Dock 替换（HackTricks 披露技巧）**：攻击者可在恶意应用的 `Info.plist` 中填入任意知名软件名称（如 `Finder`、`Google Chrome`），甚至将正版应用移出 Dock 并替换为同图标的恶意克隆体，诱使受害者误以为是正版软件在请求权限。
* **真实诱骗原话 / 界面文案**：
  * 原文未披露 DMG 下载钓鱼页的整段诱导对话原话；木马通过任意名称伪装与脱离常规路径的脚本链诱导进入权限请求阶段。

---

#### 阶段 2：诱导批准 `kTCCServiceAppleEvents` 自动化控制与屏幕录制权限

* **行为序列与强迫交互**：
  1. 当恶意应用或 `osascript` 脚本首次尝试跨进程操控受控宿主应用（如 `Finder`、`iTerm`、`Notes.app` 或 `System Events`）时，macOS 系统会弹出原生 TCC Automation（`kTCCServiceAppleEvents`）授权确认框。
  2. 由于弹窗中可能出现与正版工具完全一致的伪装名称（或利用窗口覆盖实现 TCC ClickJacking），受害者往往顺手点击 `OK` 放行控制权。
  3. 在本地实样 `NightPaw`（`d64e2688`）中，二进制同样通过 `_popen` / `_system` 调用 `osascript` 请求操控 `System Events` 篡改进程展示名，并在截屏阶段触发 `screencapture` 引发屏幕录制 TCC 授权交互。
* **真实诱骗原话 / 界面文案**：

> **【macOS 系统原生 TCC 自动化控制诱导弹窗实录（HackTricks 报告截图）】**
> * 名称伪装下的 AppleEvents 授权框：`"Finder" wants access to control "Finder". Allowing control will provide access to documents and data in "Finder", and to perform actions within that app.`（“‘Finder’想要访问并控制‘Finder’。允许控制将提供访问‘Finder’中文档和数据的权限，并允许在该应用内执行操作。”），底部提供 `Don't Allow`（不允许）与蓝色高亮 `OK`（好）按钮。

![阶段 2 实景（报告原图）：macOS 系统 TCC Automation 授权弹窗，伪装名称请求控制目标应用并附带访问文档与数据权限说明](../../../../assets/report_screenshots/p1_perm/hacktricks-wiki-a3c2342052_130a2e5c.png)

---

#### 阶段 3：借壳跨应用越权读取受保护文件、备忘录与钥匙串凭据

* **行为序列与强迫交互**：
  1. **借用 `iTerm` / `Finder` 的既有 TCC 特权（权限代理绕过）**：一旦获取 `kTCCServiceAppleEvents` 权限，原本不具备完全磁盘访问权限（FDA）的恶意进程或脚本即可向已获 FDA 授权的 `iTerm` 或 `Finder` 下发 AppleScript 指令——例如令 `iTerm` 新建会话执行 `cp ~/Desktop/private.txt /tmp`，或令 `Finder` 复制桌面受保护文件并通过 `do shell script "cat ..."` 读取内容后再删除副本。
  2. **直读备忘录数据库与历史 Notes 机制滥用**：针对用户习惯存放加密钱包助记词和恢复码的苹果备忘录，`DigitStealer` 会由命令行工具违规直接访问 `notes.sqlite` 数据库（合法工作流中几乎不会由命令行直接读取该库）；而在早期 `CVE-2021-30761` 机制中，攻击者亦可诱导 `Notes` 将受 TCC 保护的文件复制到非受保护位置存放的新建备忘录中再行读取。
  3. **钥匙串、浏览器与自动化截屏采集**：`DigitStealer` 通过 `bash` 连续高频调用内建 `security find-generic-password` 枚举钥匙串凭据，越权读取非浏览器进程上下文的浏览器凭据数据库，利用 `bash` / `python` / `osascript` 调用 `screencapture`（带 `-c`、`-pd`、`-R` 等参数；`NightPaw` 实样使用 `screencapture -x -t png -C %s 2>/dev/null`）截取屏幕，并对 `Documents`、`Desktop` 等用户目录进行压缩打包。
* **真实诱骗原话 / 界面文案**：
  * 原文未披露本阶段针对受害者的交互话术；越权代理读取、数据库窃取与截屏均在用户授权后静默执行。

---

#### 阶段 4：持久化驻留、强杀桌面钱包进程与篡改 Electron `app.asar` 收割资产

* **行为序列与强迫交互**：
  1. **用户级 LaunchAgents 持久化与 DNS 隐蔽通信**：`DigitStealer` 由 `bash`、`zsh` 或 `Python` 脚本在 `~/Library/LaunchAgents` 下创建用户级启动代理（无需提权），其 `ProgramArguments` 嵌入 `curl`、`dig`、`nslookup` 或 `osascript` 以持续拉取新载荷；随后通过高频固定节奏的 DNS `TXT` 查询与重复 `curl` HTTP `POST` 与 C2 通信，并经 `curl`、`wget`、`nc` 外传打包后的窃密数据。
  2. **强杀钱包解除文件锁并覆写 `app.asar`**：为实现持续盗币与劫持，窃密木马会先强行终止正在运行的桌面加密货币钱包进程（`Ledger Live`、`Electrum`、`Exodus`）以解除文件占用锁，随后通过多个 `curl` 分段下载并用 `>>` 拼接组装恶意文件，直接覆写篡改钱包 Electron 应用目录内的 `app.asar` 与 `app.json` 核心资源包，借此劫持后续转账或窃取私钥。
* **真实诱骗原话 / 界面文案**：
  * 原文未披露本阶段新增界面诱导话术；篡改后的钱包应用在受害者后续正常打开 `Ledger Live`、`Electrum` 或 `Exodus` 时于桌面端无感触发。

---

### 真实样本静态逆向与代码对抗特征

1. **滥用 `kTCCServiceAppleEvents` 越权操控 `iTerm` 与 `Finder` 脚本范式（HackTricks）**：
   * 借用已获得完全磁盘访问权限（FDA）的 `iTerm` 复制受保护文件：

```applescript
tell application "iTerm"
    activate
    tell current window
        create tab with default profile
    end tell
    tell current session of current window
        write text "cp ~/Desktop/private.txt /tmp"
    end tell
end tell
```

   * 借用 `Finder` 权限复制并读取桌面受保护文件后清理痕迹：

```applescript
set a_user to do shell script "logname"
tell application "Finder"
set desc to path to home folder
set copyFile to duplicate (item "private.txt" of folder "Desktop" of folder a_user of item "Users" of disk of home) to folder desc with replacing
set t to paragraphs of (do shell script "cat " & POSIX path of (copyFile as alias)) as text
end tell
do shell script "rm " & POSIX path of (copyFile as alias)
```

2. **`DigitStealer` 核心可观测命令行与进程链特征（Nebulock）**：
   * **投递执行链**：`curl → bash → osascript`、`curl | osascript`
   * **反分析与 TCC 重置**：`sysctl` 查询 `hw.optional.arm.FEAT_BTI` / `FEAT_SSBS`；`defaults read NSGlobalDomain AppleLocale`；`tccutil reset All`
   * **凭据与数据采集**：`bash → security find-generic-password`、非 `Notes.app` 进程读取 `notes.sqlite`、`osascript`/`bash`/`python` 拉起 `screencapture`（`-c`、`-pd`、`-R`）
   * **钱包篡改目标**：终止 `Ledger Live`、`Electrum`、`Exodus` 进程后向 `app.asar`、`app.json` 写入通过 `curl ... >>` 拼接的载荷。
3. **本地实样 `NightPaw`（`d64e2688`）Mach-O 静态逆向实证**：
   * **文件结构**：64 位小端 `x86_64` Mach-O（魔数 `cffaedfe07000001` / `0xfeedfacf`，体积 `73,360` 字节，`ncmds=17`，`sym_count=87`，无 Objective-C 类表），Ad-Hoc 签名标识 `nightpaw-55554944bc33838a92403baf8d0de86a77760c5e`。
   * **敏感 Entitlements**：声明 `com.apple.security.cs.allow-unsigned-executable-memory`、`com.apple.security.cs.disable-executable-page-protection`、`com.apple.security.cs.allow-dyld-environment-variables`、`com.apple.security.get-task-allow`、`com.apple.security.cs.debugger`。
   * **导入符号与高敏命令字符串**：导入 `_popen`、`_system`、`_collect_system_info`、`_generate_system_headers`；明文包含借助 `System Events` 篡改目标 PID 进程展示名与截屏的命令行：

```text
ps -p %d >/dev/null 2>&1 && osascript -e 'tell application "System Events" to set name of (first process whose unix id is %d) to "%s"' 2>/dev/null
screencapture -x -t png -C %s 2>/dev/null
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Hunting DigitStealer & macOS Infostealers: TCC Resets, Notes SQLite & Electron Wallet Tampering - Nebulock](https://nebulock.io/blog/hunting-digitstealer-behaviors-that-give-away-macos-infostealers)
  * [macOS TCC Bypasses and kTCCServiceAppleEvents Automation Abuse - HackTricks](https://hacktricks.wiki/en/macos-hardening/macos-security-and-privilege-escalation/macos-security-protections/macos-tcc/macos-tcc-bypasses/index.html)
* **真实下载样本**：
  * SHA-256 `d64e2688344c685c4156819156bdb15630d1168314b21c919eee5540b1beb54a`（`NightPaw`）：本地总库 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/NightPaw_d64e2688344c_NightPaw.zip`（归档 SHA-256：`0014ef3edb8e23d9e1a6fd0386ee88f35a57c9b06830ed488c29b4c13d0c5013`）及解包样本 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/NightPaw_d64e2688344c685c.bin`
