# [sample] WinPS1_SnakeKeylogger_2026Nov_SNAKEKMK_HMAC_AES_c36a1644（Snake Keylogger 二阶段 `SNAKEKMK.ps1` 多层加密内存加载器：HMAC-AES 校验解密、XOR 反射注入 `aspnet_compiler.exe` 与键盘/剪贴板窃密载荷实证）

* **攻击类型**：其他用户行为诱骗（Windows PowerShell 多层加密无文件内存反射加载器 / HMAC-AES + XOR Reflective `.NET` Loader -> Snake Keylogger） · 面向企业用户的商业询价单/招标书 `.wsf` 等一阶段社工附件后续投放的二阶段 PowerShell 载荷；脚本伪装为工整的 `# PS Secure Loader - HMAC-Verified AES Decryption` 工程框架，在内存经 HMAC-SHA256 校验与 AES-256-CBC 解密后，再经 Base64+XOR 解码出 `.NET` 加载器反射注入 `aspnet_compiler.exe`，最终释放内嵌的 `Snake Keylogger` 窃密主体
* **活跃时间与地区**：2026-11-25 首次捕获（原档案记录的 MalwareBazaar 收录时间，与同日/次日 `KMK` 团伙土耳其语询价单及标书 `.wsf` 投递波次同步） · 面向 Windows 桌面企业办公终端 · 样本总体积 `1,056,032` 字节（`13,602` 行，含 `769,424` 字节 AES 密文、解密后 `769,410` 字节二阶段脚本、`53,760` 字节 `.NET` 注入器 DLL 与 `233,984` 字节最终窃密 PE）；原档案未披露具体受害人数与涉案金额
* **涉事软件与样本**：
  * **样本文件名与平台**：原档案记录的 MalwareBazaar 原始交付文件名为 `SNAKEKMK.ps1`（平台：Windows PowerShell 脚本；关联同波次一阶段 `.wsf` 投递链，本 `.ps1` 本身不含假密码弹窗或网页登录框）
  * **恶意家族与内部结构标识**：`SnakeKeylogger-KMK`；外层自标 `# PS Secure Loader - HMAC-Verified AES Decryption`；中层脚本注释标注 `Variant 24B (Alt-E) [Rewritten]`；`.NET` 加载器程序集 `MACHINEE.dll`（入口类与方法 `MACHINEE.WHORE::LAUNCHER`）；内嵌最终窃密 PE 资源名 `Aubriella.Resources`（含典型 Snake Keylogger VB.NET 存根特征串）
  * **宿主机目标进程**：`C:\Windows\Microsoft.NET\Framework\v4.0.30319\aspnet_compiler.exe`
  * **网络与外传通道特征**：外层与中层 PowerShell 加载器均无硬编码网络下载 URL；静态解密第三层最终 `.NET` 窃密载荷内部含多种外传模板占位与接口，包括 `https://api[.]telegram[.]org/bot`（`%is_Telegram%`）、`SmtpClient`（`SMTP Server` / `SMTP Password`）、`%is_FTP%`、`%is_Discord%` 与 `%is_Panel%`
  * **SHA-256**：外层 `.ps1` 为 `c36a1644bbcad417b310f4994c5407bce0d36b48bf177aa2a16cd903bb08ff2c`（归档包 SHA-256：`deedf106a11c80651caa52cd452ffedac393c85c7de34e4bf4c5940d1386b99e`）；静态剥离中层 `.NET` 加载器 `MACHINEE.dll` SHA-256 为 `e63082337607f97a68281399a792c2b6b6a9118b5cf9967dbb568d3e8cbd8271`；最终内嵌 `Snake Keylogger` PE SHA-256 为 `07f8dab988b2876646005b0d7a869e42dd3cb38110a430cd953165dfbf3fbf2c`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/SnakeKeylogger-KMK_c36a1644bbca_c36a1644bbcad417b310f4994c5407bce0d36b48bf177aa2a16cd903bb08ff2c.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/SnakeKeylogger-KMK_c36a1644bbcad417.ps1`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：二阶段标准安全工程风格封装启动与 HMAC-AES 解密

* **行为序列与强迫交互**：
  1. 本 `.ps1` 脚本作为上游 `.wsf` 等一阶段社工附件拉取落地的二阶段加载器运行，源码开篇即呈现规范的工程注释头 `# PS Secure Loader - HMAC-Verified AES Decryption`，主体将 `769,424` 字节密文、HMAC 摘要、AES 密钥及 IV 分别置于 `$B64`、`$MAC`、`$KEY`、`$IV` 四个 here-string 变量中，使磁盘文件内不存在任何明文 PE 魔数（`MZ`）或窃密字符串。
  2. 脚本首先调用 `ConvertFrom-B64Chunked` 解码四组数据，使用 `Test-PayloadIntegrity`（`HMACSHA256` 常量时间异或比对）校验密文完整性。
  3. 校验通过后，调用 `Invoke-PayloadDecrypt`（`AES-256-CBC`、`PKCS7` 填充）在内存中还原 `769,410` 字节明文脚本 `$plain`，随即执行 `$sb = [ScriptBlock]::Create($plain); & $sb` 触发无文件执行，并在 `finally` 块中调用 `[Array]::Clear($keyBytes / $ivBytes)` 擦除内存密钥与 IV。
* **真实诱骗原话 / 界面文案**：

> **【脚本源码伪装工程注释与控制台输出提示】**
> * 头部注释：`"# PS Secure Loader - HMAC-Verified AES Decryption"`
> * 控制台状态回显：`"[+] Loading encrypted payload..."` -> `"[+] Integrity verified."` -> `"[+] Decryption successful. Executing..."` -> `"[+] Execution complete."`（本样本为二阶段后台加载器，无面向终端用户的钓鱼弹窗或密码输入界面）

#### 阶段 2：守卫循环检测 `aspnet_compiler` 进程与 XOR 解码中层注入器

* **行为序列与强迫交互**：
  1. 内存执行的中层 PowerShell 脚本（`128` 行，各模块标注 `Variant 24B (Alt-E) [Rewritten]`）立即启动 `Start-SentinelLoop`，设定守卫进程名 `$GuardProcess = "aspnet_compiler"` 与轮询间隔 `5` 秒。
  2. 每次循环通过 `Test-ProcessMissing` 检测系统当前是否未运行 `aspnet_compiler` 进程；若该宿主进程已存在则休眠等待，一旦缺席即进入载荷部署分支，以实现单实例守护与被终止后的自动复活。
  3. 触发部署后，脚本调用 `Restore-MaskedPayload` 对长达 `95,604` 字符的 `$maskedFragment` 执行 Base64 解码，并使用硬编码口令 `"WWaDazKR6@@^^"` 进行逐字节重复密钥异或（XOR），还原出嵌入的 `53,760` 字节 `.NET` 加载器程序集 `MACHINEE.dll`（同时将整数数组 `[byte[]]$blobData` 中的 `233,984` 字节最终 PE 准备就绪）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：反射加载 `MACHINEE.WHORE::LAUNCHER` 向系统白进程注入窃密体

* **行为序列与强迫交互**：
  1. 脚本调用 `Invoke-ReflectiveAssembly` 执行 `[Reflection.Assembly]::Load($payloadBytes)`，将 `MACHINEE.dll` 纯内存加载进 PowerShell 进程空间，避免该加载器 DLL 接触磁盘。
  2. 随即通过反射检索静态公开/非公开方法 `MACHINEE.WHORE::LAUNCHER`，并传入两项参数：目标系统合法 .NET 编译工具路径 `$hostBinary = 'C:\Windows\Microsoft.NET\Framework\v4.0.30319\aspnet_compiler.exe'` 与终载荷字节数组 `$blobData`（起始字节为 `77, 90, 144, 0`，即 `MZ` PE 文件头）。
  3. `LAUNCHER` 借助进程镂空/内存注入技术以 `aspnet_compiler.exe` 为傀儡进程承载并运行内嵌的最终窃密木马，使外联与窃取行为均挂靠于微软签名系统程序名下。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：`Snake Keylogger` 主体激活实施键盘记录、剪贴板与浏览器窃密

* **行为序列与强迫交互**：
  1. 经静态剥离解密验证，注入至 `aspnet_compiler.exe` 的 `233,984` 字节 `.NET` 可执行程序（`Aubriella.Resources`）确认为 `Snake Keylogger` 窃密木马存根。
  2. 其内部包含系统键盘钩子监听（`KeyboardProc` / `get_Keyboard`）、剪贴板数据窃取（`GetClipboardData` / `IsClipboardFormatAvailable`）、定时屏幕截图（`Recovered Screenshot |` / `- Screenshot Logs ID -`）以及基于路径遍历的 Chrome / Chrome Canary 等浏览器凭据与数据库采集逻辑。
  3. 同时程序集内预设了宿主指纹收集字段（`PC Name:`、`Client IP:`、`Country Name:`、`Region Name:`、`TimeZone:`）与多渠道数据回传模块，支持经由 SMTP 邮件（`SmtpClient`）、Telegram Bot API（`https://api[.]telegram[.]org/bot`）、FTP、Discord 或 Web 面板完成凭据外传。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **三层嵌套解密链路与规范化“安全加载器”编码伪装实证**：
  * 样本外层与中层高度一致地采用了标准企业工程化的结构注释、参数验证与 `try/finally` 内存清理写法（与同日活跃的 `KMK` 团伙规范注释 `.wsf` 下载器形成风格呼应），外层仅保留密文块与密码学解密原语：
```powershell
# 第一层：外层 1.05 MB PS1 加密壳（SHA-256: c36a1644...）
if (-not (Test-PayloadIntegrity -Data $payloadBytes -Mac $macBytes -Key $keyBytes)) {
    throw 'Integrity check failed - payload may have been tampered with.'
}
$plain = Invoke-PayloadDecrypt -Cipher $payloadBytes -Key $keyBytes -IV $ivBytes
$sb = [ScriptBlock]::Create($plain)
& $sb
[Array]::Clear($keyBytes, 0, $keyBytes.Length)
[Array]::Clear($ivBytes,  0, $ivBytes.Length)
```
* **静态解密还原出的第二层反射注入与守卫循环实证**：
  * 通过对样本内嵌 `$B64`、`$MAC`、`$KEY`、`$IV` 执行离线静态 HMAC-SHA256 校验（验证通过）及 AES-256-CBC 解密，还原出完整 128 行中层加载器，清晰暴露 Base64+XOR 解码、`.NET` 反射及 `aspnet_compiler.exe` 宿主注入参数：
```powershell
# 第二层：AES 解密后的内存加载器核心逻辑（Variant 24B (Alt-E) [Rewritten]）
$maskKey = "WWaDazKR6@@^^"
while ($true) {
    if (-not (Test-ProcessMissing -ProcessName "aspnet_compiler")) {
        Start-Sleep -Seconds $PollSeconds
        continue
    }
    $unmasked = Restore-MaskedPayload -EncodedBlob $maskedFragment -Passphrase $maskKey
    $payloadBytes = [Convert]::FromBase64String($unmasked)   # MACHINEE.dll (53,760 字节)
    $hostBinary = 'C:\Windows\Microsoft.NET\Framework\v4.0.30319\aspnet_compiler.exe'
    [byte[]]$blobData = (77,90,144,0,3,0,0,0,...)          # 内嵌 Snake Keylogger PE (233,984 字节)
    $outcome = Invoke-ReflectiveAssembly -AssemblyBlob $payloadBytes `
                                         -ClassName 'MACHINEE.WHORE' `
                                         -EntryMethod 'LAUNCHER' `
                                         -MethodArgs @($hostBinary, $blobData)
    Start-Sleep -Seconds $PollSeconds
}
```
* **第三层最终 PE 静态字符串核验**：
  * 对 `$blobData`（`233,984` 字节 `.NET` PE，SHA-256：`07f8dab988b2876646005b0d7a869e42dd3cb38110a430cd953165dfbf3fbf2c`）静态字符串扫描确认包含 `Aubriella.Resources`、`BsrOkyiChvpfhAkipZAxnnChkMGkLnAiZhGMyrnJfULiDGkfTkrTELinhfkLkJrkDExMvkEUCxUkUGr`、`KeyboardProc`、`GetClipboardData`、`Recovered From: Chrome Canary`、`SmtpClient` 与 `https://api[.]telegram[.]org/bot` 等 `Snake Keylogger` 核心特征。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本案基于本地归档实样多层静态解密逆向与原样本档案整理）
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/c36a1644bbcad417b310f4994c5407bce0d36b48bf177aa2a16cd903bb08ff2c/](https://bazaar.abuse.ch/sample/c36a1644bbcad417b310f4994c5407bce0d36b48bf177aa2a16cd903bb08ff2c/)（来源池：`MalwareBazaar_Live_2026`；原档案记录原始交付名 `SNAKEKMK.ps1`；归档 SHA-256：`deedf106a11c80651caa52cd452ffedac393c85c7de34e4bf4c5940d1386b99e`）
  * **SHA-256**：`c36a1644bbcad417b310f4994c5407bce0d36b48bf177aa2a16cd903bb08ff2c`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/SnakeKeylogger-KMK_c36a1644bbca_c36a1644bbcad417b310f4994c5407bce0d36b48bf177aa2a16cd903bb08ff2c.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/SnakeKeylogger-KMK_c36a1644bbcad417.ps1`
  * **关联本地历史归档路径**：[c36a1644bbcad417b310f4994c5407bce0d36b48bf177aa2a16cd903bb08ff2c.ps1](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/c36a1644bbcad417/c36a1644bbcad417b310f4994c5407bce0d36b48bf177aa2a16cd903bb08ff2c.ps1)；[c36a1644bbcad417b310f4994c5407bce0d36b48bf177aa2a16cd903bb08ff2c.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/c36a1644bbcad417b310f4994c5407bce0d36b48bf177aa2a16cd903bb08ff2c.zip)（解压密码：`infected`）
