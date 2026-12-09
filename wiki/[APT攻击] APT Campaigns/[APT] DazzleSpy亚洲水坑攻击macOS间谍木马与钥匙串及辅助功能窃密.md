# [APT] DazzleSpy亚洲水坑攻击macOS间谍木马与钥匙串及辅助功能窃密

* **攻击类型**：亚洲水坑攻击投放原生 macOS APT 间谍木马（Safari 浏览器漏洞链投递、系统进程名 `softwareupdate` 伪装、原生辅助功能 TCC 授权诱导、钥匙串全量遍历转储与音视频监听）
* **活跃时间与地区**：2021–2022 年（ESET WeLiveSecurity 于 2022 年 1 月 25 日披露，Objective-See 随后发布样本深度分析） · 亚洲多起水坑攻击（公开分析指向香港新闻站点等目标） · 原文与本地样本档案未披露具体受害人数、总感染量或经济损失金额。
* **涉事软件与样本**：
  * **恶意家族**：`DazzleSpy`
  * **伪装载体与进程名**：落盘可执行文件命名为 `softwareupdate`（冒充 macOS 系统自带 `/usr/sbin/softwareupdate`），内部包含 `AutoupdateClassObject` 类
  * **签名证书**：无代码签名证书（实测 `x86_64` Mach-O 未签名，`signed=false`，无 Entitlements 与官方 Apple 签名）
  * **高危框架与 API**：`Security.framework`、`AVFoundation`、`VideoToolbox`、`CoreMedia`、`CoreWLAN`、`_SecItemCopyMatching`、`_AXIsProcessTrustedWithOptions`、`_CGEventPost`、`_OBJC_CLASS_$_AVCaptureScreenInput`、`_AVCaptureSession`、`_IORegisterForSystemPower`、`_NSTask`
  * **实测样本 SHA-256 与本地样本总库路径**：
    * `DazzleSpy`（`DazzleSpy/softwareupdate`，`708,720` 字节 x86_64 Mach-O）：`f9ad42a9bd9ade188e997845cae1b0587bf496a35c3bffacd20fefe07860a348` | `样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/DazzleSpy_f9ad42a9bd9a_DazzleSpy.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/DazzleSpy_f9ad42a9bd9ade18.bin`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：亚洲水坑站点与 Safari 漏洞链静默投递

* **行为序列与强迫交互**：
  1. **水坑站点埋伏**：攻击者在亚洲地区特定新闻或关注站点（公开分析指向香港新闻站点）植入恶意利用代码。
  2. **漏洞链落地可执行体**：受害者使用 macOS Safari 浏览器访问被控水坑页面时，恶意载荷经浏览器漏洞链无交互投递落地，在磁盘上释放单文件 `x86_64` 原生 Objective-C Mach-O 木马（`708,720` 字节）。
* **真实诱骗原话 / 界面文案**：本阶段通过水坑站点浏览器漏洞静默投递，无钓鱼下载弹窗或诱导安装文案。

#### 阶段 2：冒名 `softwareupdate` 系统组件伪装与持久驻留

* **行为序列与强迫交互**：
  1. **系统更新进程马甲伪装**：木马将自身可执行文件名直接命名为 `softwareupdate`（冒充系统合法路径 `/usr/sbin/softwareupdate`），并在内部实现 `AutoupdateClassObject` 类进一步模拟系统自动更新组件逻辑，以混淆管理员与终端用户的进程排查判断。
  2. **持久化驻留**：据公开安全报告分析，木马落地后通过注册 `LaunchAgents` 持久化项实现重启自启（实测本地二进制中未直接出现硬编码 plist 路径字符串）。
* **真实诱骗原话 / 界面文案**：样本自身不绘制独立弹窗或诱导 UI，完全依靠 `softwareupdate` 系统更新进程名进行身份伪装。

#### 阶段 3：借系统马甲触发原生辅助功能 TCC 授权

* **行为序列与强迫交互**：
  1. **调用原生辅助功能检测接口**：木马不自绘假权限框或假密码框，而是直接调用 `_AXIsProcessTrustedWithOptions`。
  2. **依托系统名合理化“控制电脑”授权**：当 macOS 系统弹出原生 TCC 辅助功能授权提示时，由于进程名显示为 `softwareupdate`，“系统软件更新组件请求控制电脑”在用户视角下更具合理性，从而降低受害者拒绝授权的概率。
* **真实诱骗原话 / 界面文案**：木马未包含自绘弹窗文案，授权交互完全依赖 macOS 系统原生辅助功能提示框；二进制内部针对钥匙串各条目空结果保留有日志提示字串 `'No Generic Password Keychain items found.'`。

#### 阶段 4：钥匙串全类目转储、音视频监控与远程控制

* **行为序列与强迫交互**：
  1. **钥匙串全量遍历窃取**：核心模块 `KeychainClassObject` 链接 `Security.framework` 并调用 `_SecItemCopyMatching`，经 `getKeychainObjectsForSecClass:`、`getPasswordFromSecKeychainItemRef:` 与 `dumpKeychain` 等方法，通过 `printGenericPassword`、`printInternetPassword`、`printCertificate`、`printIdentity` 枚举导出系统钥匙串中的通用密码、互联网密码、数字证书与私钥身份。
  2. **屏幕录制与音视频窃听**：链接 `AVFoundation`、`VideoToolbox` 与 `CoreMedia`，调用 `_OBJC_CLASS_$_AVCaptureScreenInput` 与 `_AVCaptureSession` 采集屏幕画面及摄像头/麦克风音视频流。
  3. **交互注入、系统状态收集与远控**：调用 `_CGEventPost` 注入合成输入事件（支撑远程控制），通过 `_NSTask` 执行系统命令、`_IORegisterForSystemPower` 监听电源/休眠状态、`CoreWLAN` 收集 Wi-Fi 环境信息，并包含 `unzipFile:toPath:` 压缩归档操作（公开报告同时披露其涵盖浏览器窃密与代理劫持能力；实测本地二进制内 `urls` 为空，未硬编码明文 C2 域名）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 二进制属性与开发者工程路径泄露**：
  * 核心载荷 `DazzleSpy/softwareupdate` 为 64 位 `x86_64` Mach-O（magic `cffaedfe`），实测体积 `708,720` 字节，含 `5,383` 个符号，`code_sig.signed=false`（无代码签名、无证书与 Entitlements）。
  * 目标文件保留了构建者的完整工程源码路径，暴露其内部代号 `osxrk_commandLine`：
    ```text
    /Users/wangping/pangu/create_source/poke/osxrk_commandLine/module/KeychainClassObject.m
    /Users/wangping/pangu/create_source/poke/osxrk_commandLine/module/KeychainClassObject.o
    ```
* **Objective-C 核心类、方法与系统导入符号**：
  * **身份伪装与钥匙串转储类/方法**：
    * `AutoupdateClassObject`、`KeychainClassObject`
    * `-[KeychainClassObject getKeychainObjectsForSecClass:]`
    * `getPasswordFromSecKeychainItemRef:`、`dumpKeychain`
    * `printGenericPassword`、`printInternetPassword`、`printCertificate`、`printIdentity`
    * `unzipFile:toPath:`
    * 明文状态提示字串：`'No Generic Password Keychain items found.'`
  * **关键系统导入符号与链接框架**：
    * 导入符号：`_SecItemCopyMatching`、`_AXIsProcessTrustedWithOptions`、`_CGEventPost`、`_OBJC_CLASS_$_AVCaptureScreenInput`、`_AVCaptureSession`、`_IORegisterForSystemPower`、`_NSTask`
    * 链接框架：`/System/Library/Frameworks/Security.framework`、`AVFoundation`、`VideoToolbox`、`CoreMedia`、`CoreWLAN`

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Objective-See: DazzleSpy macOS Malware Analysis (blog_0x6D)](https://objective-see.com/blog/blog_0x6D.html)
  * [ESET WeLiveSecurity: Watering hole deploys new macOS malware DazzleSpy in Asia](https://www.welivesecurity.com/2022/01/25/watering-hole-deploys-new-macos-malware-dazzlespy-asia/)
* **真实下载样本**：
  * **DazzleSpy (`DazzleSpy/softwareupdate`)**：[VirusTotal](https://www.virustotal.com/gui/file/f9ad42a9bd9ade188e997845cae1b0587bf496a35c3bffacd20fefe07860a348) | SHA-256: `f9ad42a9bd9ade188e997845cae1b0587bf496a35c3bffacd20fefe07860a348` | 本地路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/DazzleSpy_f9ad42a9bd9a_DazzleSpy.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/DazzleSpy_f9ad42a9bd9ade18.bin`
