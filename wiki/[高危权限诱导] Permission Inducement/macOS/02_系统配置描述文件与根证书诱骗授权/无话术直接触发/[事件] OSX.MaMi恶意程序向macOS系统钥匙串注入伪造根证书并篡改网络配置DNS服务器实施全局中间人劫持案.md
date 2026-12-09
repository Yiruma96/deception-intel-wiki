# [事件] OSX.MaMi恶意程序向macOS系统钥匙串注入伪造根证书并篡改网络配置DNS服务器实施全局中间人劫持案

* **攻击类型**：高危权限诱导 · macOS 恶意可执行程序提权、系统钥匙串流氓根证书（Root CA）注入与全局 DNS 劫持中间人攻击（MiTM）
* **活跃时间与地区**：2018-01-11 公开披露（样本内嵌应用版本号 `1.1.0`，加密配置 `installer_id` 为 `1359747970602718687`；可溯源至 2015 年 Windows 家族 `DNSUnlocker`），波及全球 macOS 用户（发现时 VirusTotal 59 款杀毒引擎检出率为 `0/59`）
* **涉事软件与样本**：
  * **恶意家族**：OSX/MaMi（核心配置类名为 `SBMaMiSettings`；底层产品配置名 `dnsChanger`）
  * **涉案域名与分发地址**：恶意样本分发域名 `http://regardens.info/`（请求路径 `/dcdata`）；C2 活动上报域名 `honouncil.info`、`gorensin.info`、`squartera.info`
  * **劫持后恶意 DNS 服务器**：`82.163.143.135`、`82.163.142.137`（关联 Windows 同源木马 `DNSUnlocker` 曾使用 `82.163.143.172`、`82.163.142.174`）
  * **伪造根证书（Root CA）**：下载暂存路径 `/Users/user/Desktop/dcdata.bin`；颁发者/主体 `C=IL, ST=Gush Dan, L=Hertzilia, O=GreenTeam Internet, Ltd., OU=Web, CN=cloudguard.me`；序列号 `b6:e1:ab:f3:8b:9a:b4:1a`；有效期 `2014-07-23 17:25:15 GMT` 至 `2044-07-15 17:25:15 GMT`；SHA-1 指纹 `26:D9:E6:07:FF:F0:C5:8C:78:44:B4:7F:F8:B6:E0:79:E5:A2:22:0E`
  * **本地实测样本（OSX.MaMi）**：
    * 主载荷 SHA-256：`5586be30d505216bdc912605481f9c8c7bfd52748f66c5e212160f6b31fd8571`（无签名 64 位 `x86_64` Mach-O，内部名为 `dcdata`，体积 `565,673` 字节）
    * 样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/OSX.MaMi_5586be30d505_MaMi.zip`；`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/OSX.MaMi_5586be30d505216b.bin`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（社会工程学与恶意下载投递）

* **行为序列与强迫交互**：
  1. 攻击者通过恶意电子邮件、网页端虚假安全告警或弹窗、以及社工诱导方式（Objective-See 推测的常见投递面）诱骗 macOS 用户接触并下载恶意文件；在 Malwarebytes 论坛真实求助案例中，用户 `MikeOfMaine` 表示其协助的一位教师同事“意外安装了某个程序（accidentally installed something）”。
  2. 恶意二进制被托管于 `http://regardens.info/` 等站点，通过 HTTP 重定向（`301 Moved Permanently`）引导至 `/dcdata` 下载 `565,673` 字节的无签名 64 位 Mach-O 可执行文件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（Objective-See 指出发现初期尚不明确具体感染入口，推测可能通过恶意邮件、网页虚假安全告警/弹窗或社工方式投递）。

#### 阶段 2：二进制落地与提权/环境探测

* **行为序列与强迫交互**：
  1. 恶意程序以 `x86_64` 无签名 Mach-O 形态（内部标识 `dcdata`）在目标 Mac 上启动，由于刚现身时 VirusTotal 59 款安全软件全部将其标记为安全（`0/59`），得以逃避传统特征拦截。
  2. 在本地实测样本静态分析中，程序链接 `/usr/bin/xattr` 用于剥离 macOS 隔离属性（quarantine），并导入 `NSAlert`、`NSAppleScript` 与 `NSTask`；同时通过 `SBCryptoSystem` 类的 `+isAdmin`、`+elevatePrivilegesWithParams:` 与 `+relaunchWithPrivilegesAndParams:` 检测并尝试获取管理员权限以执行后续系统级变更。
  3. 样本内部通过 `SBSystemInfo`（`getSerial`、`getEthernetMacAddress`、`getHID`、`getProcessList`）及 `http://cnn.com`、`http://bbc.com` 连通性探测采集宿主硬件与网络状态。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段弹窗逐字话术。

![阶段 2 实景（报告原图）：Wireshark 抓包显示通过 HTTP 请求 `GET /dcdata` 获取 565,673 字节 `application/octet-stream` 恶意 Mach-O 二进制载荷](../../../../assets/report_screenshots/p1_perm/objective-see-org-e4cca17ead_636281c1.png)

#### 阶段 3：系统钥匙串注入伪造根证书与 DNS 配置篡改

* **行为序列与强迫交互**：
  1. 恶意程序在 `-[AppDelegate applicationDidFinishLaunching:]` 中调用 `[SBConfigManager setDefaultConfiguration:...]` 解密内嵌配置，提取出目标 DNS 列表 `("82.163.143.135", "82.163.142.137")` 及 C2 域名。
  2. 调用 `-[AppDelegate setupCert]` 下载伪造根证书 `dcdata.bin`（`CN=cloudguard.me`，颁发机构 `GreenTeam Internet, Ltd.`），并执行命令行工具 `/usr/bin/security` 将其作为受信任根证书（`trustRoot`）静默写入 macOS 系统钥匙串 `/Library/Keychains/System.keychain`。
  3. 调用 `-[AppDelegate setupDNS]`，先通过 `/bin/cp` 将 `/Library/Preferences/SystemConfiguration/preferences.plist` 备份为 `preferences.plist.old`，随后直接修改 `preferences.plist` 中的 `DNS -> ServerAddresses`（样本符号亦包含 `+[SBSystemInfo setDNSServers:]`），将本机 DNS 服务器锁定为 `82.163.143.135` 与 `82.163.142.137`。
  4. 即使部分被感染用户如 `MikeOfMaine` 案例中所述手动删除了上述 DNS 条目，DNS 劫持条目仍会反复恢复；Objective-See 实测显示该程序在完成系统设置篡改后还会尝试自删除（self-delete），并内置了 LaunchAgent plist 模板（`SBMaMiSettings`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：全局中间人劫持、截屏窃密与远控扩展

* **行为序列与强迫交互**：
  1. 由于系统所有 DNS 查询均被导流至攻击者控制的 `82.163.143.135` 与 `82.163.142.137`，攻击者可将受害者访问的正常网站域名解析至恶意/仿冒中间人服务器。
  2. 由于 `cloudguard.me` 根证书已被信任并驻留于 `System.keychain`，受害者浏览器访问 HTTPS 站点时不会弹出任何证书安全警告，攻击者从而实现加密流量解密（MiTM）、凭据窃取或网页广告注入。
  3. 样本内部还实现了桌面截屏（`-[AppDelegate takeScreenshotAt:]` / `_CGWindowListCreateImage`）、剪贴板读取（`NSPasteboard`）、模拟鼠标点击（`-[AppDelegate mouseClick:]`）、AppleScript 执行（`-[AppDelegate runAppleScript:]`）、文件上传下载（`SBNetwork`）及系统命令执行（`SBFileSystem`），并向 `honouncil.info`、`gorensin.info`、`squartera.info` 发送经加密且附带配置参数的 HTTP 报告（`dnsChanger_activity` 与 `time_report`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 4 实景（报告原图）：Malwarebytes 论坛用户 `MikeOfMaine` 求助帖“DNS Hijacked”，记录同事电脑意外安装未知程序后 DNS 被锁定为 `82.163.143.135` 与 `82.163.142.137` 且手动删除后仍反复恢复的在野症状](../../../../assets/report_screenshots/p1_perm/objective-see-org-e4cca17ead_e22c0497.png)

---


![阶段 1 实景（序列实拍参照）：macOS 终端指令与安装引导结合原生系统密码弹窗参照场景](../../../../assets/samples/macos/ref_lab_jamf_dev_terminal_installer.png)

![阶段 3 实景（序列实拍参照）：macOS 应用权限引导弹窗参照（展示引导用户前往系统设置开启 Screen Recording 屏幕录制与 Accessibility 辅助功能权限的交互流）](../../../../assets/samples/macos/ref_tcc_macos_screen_recording_guide.png)

### 真实样本静态逆向与代码对抗特征

* **本地样本元数据与核心依赖（`5586be30d505`）**：
  * 文件体积 `565,673` 字节，64 位 `x86_64` Mach-O 可执行文件（魔数 `cffaedfe`），无代码签名。
  * 链接核心系统框架：`Security`、`SystemConfiguration`、`IOKit`、`CoreGraphics`（符号数 `2184`，加载命令数 `27`）。
* **关键类与敏感能力方法（Objective-C Class Dump）**：
  * `AppDelegate`：`setupCert`、`setupDNS`、`takeScreenshotAt:`、`mouseClick:`、`runAppleScript:`
  * `SBMaMiSettings`：`initMaMiSettings`、`programArguments`、`runAtLoad`、`launchOnlyOnce`
  * `SBNetwork`：`+downloadFile:atPath:`、`+sendAsyncRequestWithUrls:andMethod:andBody:`
  * `SBFileSystem`：`+writeString:toPath:`、`+runCmd:andPipeToCmd:withParams:andParams2:`、`+runCmd:withParams:`、`+runCmd:withParams:andUser:`
  * `SBCryptoSystem`：`+isAdmin`、`+elevatePrivilegesWithParams:`、`+relaunchWithPrivilegesAndParams:`
  * `SBSystemInfo`：`getDNSServers`、`setDNSServers:`、`getSerial`、`getEthernetMacAddress`、`getHID`、`getProcessList`
  * 导入类与 API：`_CGWindowListCreateImage`、`NSAlert`、`NSAppleScript`、`NSTask`、`NSPasteboard`、`/usr/bin/xattr`、`ASIHTTPRequest`（`saveCredentialsToKeychain:`、`saveProxyCredentialsToKeychain:`、`useKeychainPersistence`）。
* **根证书注入与 DNS 篡改执行命令行（Process Monitor 实录）**：
  ```text
  path: /usr/bin/security
  args: (
      "/usr/bin/security",
      "add-trusted-cert",
      "-d",
      "-r",
      trustRoot,
      "-k",
      "/Library/Keychains/System.keychain",
      "/Users/user/Desktop/dcdata.bin"
  )

  path: /bin/cp
  args: (
      "/bin/cp",
      "/Library/Preferences/SystemConfiguration/preferences.plist",
      "/Library/Preferences/SystemConfiguration/preferences.plist.old"
  )
  ```
* **持久化 Launchd Plist 模板与解密后核心配置节选**：
  ```text
  # Launchd Plist 动态构造模板
  HeaderStage = "<?xml version=\"1.0\" encoding=\"UTF-8\"?><!DOCTYPE plist PUBLIC \"-//Apple//DTD PLIST 1.0//EN\" \"http://www.apple.com/DTDs/PropertyList-1.0.dtd\"><plist version=\"1.0\"><dict>";
  LabelStage = "<key>Label</key><string>%Label%</string>";
  ProgramArguments = "<key>ProgramArguments</key><array><string>/bin/sh</string><string>-c</string><string>%ProgramArguments%</string></array>";
  RunAtLoad = "<key>RunAtLoad</key><true/>";
  KeepAlive = "<key>KeepAlive</key><true/>";
  AbandonProcessGroup = "<key>AbandonProcessGroup</key><true/>";

  # 解密后的 dnsChanger 关键配置
  "setup_dns" = (
      "82.163.143.135",
      "82.163.142.137"
  );
  "shared_storage" = "/Users/%USER_NAME%/Library/Application Support";
  domains = ( "honouncil.info", "gorensin.info" ); // dnsChanger_activity
  domains = ( "squartera.info" );                  // time_report
  ```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Analyzing a New macOS DNS Hijacker and Root CA Installer: OSX/MaMi - Objective-See](https://objective-see.org/blog/blog_0x26.html)
  * [Check Point macOS Malware Encyclopedia: OSX/MaMi DNS & Root Certificate MiTM](https://macos.checkpoint.com/families/Mami)
* **真实下载样本**：
  * 本地实样归档（`OSX.MaMi`）：SHA-256 `5586be30d505216bdc912605481f9c8c7bfd52748f66c5e212160f6b31fd8571`，归档路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/OSX.MaMi_5586be30d505_MaMi.zip` 与 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/OSX.MaMi_5586be30d505216b.bin`
* 本案基于本地恶意样本实体及历史归档记录整理（归档内 `readme.txt` 附带 Objective-See 参考线索：`hxxps://objective-see[.]org/blog/blog_0x26[.]html`）。
* 归档包 SHA-256：`be8bf9b7942006513579b0df1c619ca18d70f7379d4f50fb9ebd7ea306877e15`（`MaMi.zip`）
* 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/OSX.MaMi_5586be30d505_MaMi.zip`；`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/OSX.MaMi_5586be30d505216b.bin`
* 本地解包实样路径：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\5586be30d505216b\inner_extracted\5586be30_MaMi`
* [The state of Mac malware - Malwarebytes Labs](https://www.malwarebytes.com/blog/news/2018/03/the-state-of-mac-malware)
