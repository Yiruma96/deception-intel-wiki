# [sample] PasivRobber macOS 原生客户端冷启动假报错门控与双 TCC 权限锁死分析（0fd32b8f / M3-01）

* **攻击类型**：高危权限诱导 · macOS 冷启动假报错门控与双 TCC 隐私权限（完全磁盘访问 + 屏幕录制）强制授权窃密
* **活跃时间与地区**：Objective-See macOS Malware Collection 收录样本（`M3-01`） · 目标平台 macOS（x86_64） · 单包实测样本
* **涉事软件与样本**：
  * 恶意家族：PasivRobber
  * 归档与载荷成员：`PasivRobber.zip`（`80,812,144` 字节），内含未签名 x86_64 Mach-O 原生可执行文件 `PasivRobber/wsus`（`8,136,408` 字节，`signature_status = unsigned`，无 entitlements，`sym_count = 45,694`）、安装包 `PasivRobber/zmn2.0.6839.pkg`（`78,418,345` 字节）及 54 字节 `readme.txt`（含分析链接 `https://www.kandji.io/blog/pasivrobber`）
  * 探测 TCC 服务与系统框架：`com.apple.TCC`、`kTCCServiceSystemPolicyAllFiles`（完全磁盘访问）、`kTCCServiceScreenCapture`（屏幕录制）；链接 `AVFoundation`、`CoreMedia`、`CoreVideo`、`CoreGraphics`
  * 持久化与窃密靶点：`LaunchDaemons/com.myam.plist`；`CGDisplayCreateImage`；`/Desktop/`、`/Documents/`
  * 样本哈希与总库路径：`wsus` 内层 SHA-256 `0fd32b8f304531e121e19a50f64586a446bf74818caa645bad8d6b71673a350a` · 本地样本总库 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/PasivRobber_0fd32b8f3045_PasivRobber.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/PasivRobber_0fd32b8f304531e1.bin`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：未签名客户端投递、系统版本探测与 Gatekeeper 放行

* **行为序列与强迫交互**：
  1. 归档 `PasivRobber.zip` 解包后落地未签名的 8.1 MB x86_64 原生 Mach-O 程序 `wsus`（同归档另附 78.4 MB 的 `zmn2.0.6839.pkg` 安装包）。
  2. 因 `wsus` 未携带任何开发者签名证书及 entitlements，首次执行会被 macOS Gatekeeper 拦截，需诱使用户前往「系统设置 -> 隐私与安全性」手动点击放行（`Open Anyway` / 仍要打开）。
  3. 进程启动后调用 `__CFCopySystemVersionDictionary` 与 `CMsgCenterClient::CheckSystemVersionUpper` 探测当前 macOS 系统版本，以适配不同系统版本下隐私设置面板的跳转路径。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段自定义诱导话术（同序列官方系统面板参照展示 Gatekeeper 拦截后的 `"Example App" was blocked to protect your Mac.` 与 `Open Anyway` 放行按钮）。

![阶段 1 实景（同序列官方系统界面参照）：macOS「隐私与安全性」设置面板，展示未验证应用被拦截提示与「Open Anyway（仍要打开）」手动放行入口](../../../../assets/samples/macos/ref_official_apple_privacy_security_pane.png)

#### 阶段 2：冷启动零业务假报错锁死与 TCC 权限状态轮询闭环

* **行为序列与强迫交互**：
  1. `wsus` 冷启动后不呈现任何正常业务功能界面，直接持续轮询探测 `kTCCServiceSystemPolicyAllFiles`（完全磁盘访问）与 `kTCCServiceScreenCapture`（屏幕录制）两项高危 TCC 权限状态。
  2. 只要检测到必要权限尚未授予，主窗口即反复弹出「完全磁盘访问权限添加失败、请检查」的故障报错，彻底封堵「跳过」或「降级运行」入口，利用配置失败焦虑迫使用户前往系统设置授权；直至轮询检测到权限通过后，界面才切换为授权成功确认状态。
* **真实诱骗原话 / 界面文案**：

> **【权限门控循环报错与授权通过确认提示（报告归档原文）】**
> * `"Fail, Add full Disk access fail, please checking..."`（失败，添加完全磁盘访问权限失败，请检查……）
> * `"Success, Add full disk access success !"`（成功，添加完全磁盘访问权限成功！）
>
> **【同序列冷启动假兼容性故障阻断页参照文案】**
> * `"Please click the ▶ button on the top bar to continue. The file couldn't be opened due to a compatibility issue. This usually happens when required components or extensions are missing. Launching the 'Compatibility Wizard' with ▶ (or ⌘+R) will resolve the issue. It will automatically install the latest components and required extensions."`（请点击顶栏 ▶ 按钮继续。由于兼容性问题无法打开该文件，这通常在缺少必需组件或扩展时发生。使用 ▶ 或 ⌘+R 启动「兼容性向导」将解决此问题，它将自动安装最新组件和必需扩展。）

![阶段 2 实景（同序列真实案例界面参照）：macOS 冷启动零业务假兼容性报错阻断页，无常规关闭或跳过入口，迫使用户按指引操作](../../../../assets/samples/macos/ref_lab_darktrace_fake_compat_error.png)

#### 阶段 3：跳转系统隐私面板诱导勾选 TCC 高危开关与防撤权轮询

* **行为序列与强迫交互**：
  1. 假报错页面诱导用户跳转至系统设置「隐私与安全性」面板（对应 `x-apple.systempreferences:com.apple.preference.security?Privacy_ScreenCapture` 与 `?Privacy_AllFiles` 深链路径），手动解锁并在权限列表中勾选放行恶意组件。
  2. 授权生效后，木马后台仍持续轮询检查 TCC 权限状态，一旦权限被用户撤销即重新触发阻断提醒以维持权限驻留。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段应用内额外自定义话术（系统设置页展示标准解锁提示 `"Click the lock to make changes."` 与授权勾选列表）。

![阶段 3 实景（同序列真实系统权限界面参照）：macOS Security & Privacy 的 Privacy 面板，展示高危 TCC 权限列表勾选状态及底部解锁修改提示](../../../../assets/samples/macos/ref_lab_objsee_coldroot_tcc_accessibility.png)

#### 阶段 4：LaunchDaemon 系统级持久化、增量截屏与敏感目录窃取

* **行为序列与强迫交互**：
  1. 获权后，木马通过写入 `LaunchDaemons/com.myam.plist` 扎根系统级启动守护项，实现长期后台驻留。
  2. 调用 `CGDisplayCreateImage` 及内置 `ScreenCaptureLite::CaptureScreen`、`GetRects`、`GetDifs` 模块进行多屏捕获与低开销脏矩形差分持续截屏。
  3. 借助 `sqlite3_exec_callback` 等数据读取逻辑遍历并打包 `/Desktop/` 与 `/Documents/` 目录下的敏感文件外传。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（全程后台静默运行）。

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 二进制与归档结构**：`PasivRobber/wsus` 为 x86_64 架构原生 Mach-O 可执行文件（magic `cffaedfe`，文件大小 `8,136,408` 字节，符号数 `sym_count = 45,694`，`signed = false`，`entitlements = []`）；同归档包含未解包成员 `PasivRobber/zmn2.0.6839.pkg`（`78,418,345` 字节）与 54 字节 `readme.txt`。
* **C++ 符号表实证锚点**：
  * 屏幕捕获与差分模块：`__ZN13ScreenCapture17ScreenCaptureLite13CaptureScreenERNSt3__16vectorINS_17MonitorScreenInfoENS1_9allocatorIS3_EEEEbiii`，以及 `GetRects`、`GetDifs`。
  * 系统服务与版本探测：`__ZN14CSystemService18CSystemServiceImplC1Ev`、`__ZN16CMsgCenterClient23CheckSystemVersionUpperEiiRKNSt3__112basic_string...`、`__CFCopySystemVersionDictionary`。
  * 本地数据库批量取数：`__Z21sqlite3_exec_callbackPviPPcS1_`。
  * 动态链接框架：`AVFoundation`、`CoreMedia`、`CoreVideo`、`CoreGraphics`。
* **静态与动态分析边界**：`wsus` 的截屏模块、系统版本探测、SQLite 回调与无签名特征均由本地 Mach-O 符号表直接证实；因样本本身无明文行为指示字符串，其 TCC 服务键轮询、`"Fail, Add full Disk access fail, please checking..."` 报错文案、`CGDisplayCreateImage` 调用及 `LaunchDaemons/com.myam.plist` 持久化细节源自 Objective-See 与 Kandji 对该家族的外部动态分析归档。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Kandji Blog: PasivRobber（归档内 `readme.txt` 附带分析外链）](https://www.kandji.io/blog/pasivrobber)
* **真实下载样本**：
  * Objective-See macOS Malware Collection 收录样本（`PasivRobber.zip` / `M3-01`），内层 `wsus` 完整 SHA-256：`0fd32b8f304531e121e19a50f64586a446bf74818caa645bad8d6b71673a350a`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/PasivRobber_0fd32b8f3045_PasivRobber.zip` 与 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/PasivRobber_0fd32b8f304531e1.bin`（历史本地落盘对照路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\PasivRobber.zip`、`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\objectivesee_pas\inner_extracted\0fd32b8f_wsus`）
