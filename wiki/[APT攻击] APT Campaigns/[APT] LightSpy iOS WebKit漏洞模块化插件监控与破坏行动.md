# [APT] LightSpy iOS WebKit漏洞模块化插件监控与破坏行动

* **攻击类型**：跨平台 APT 模块化间谍软件行动（本地新闻水坑链接诱导访问 + Safari WebKit 1-day 漏洞链静默逃逸与越狱提权 + 伪装系统库/越狱证书签名 + 多达 28 个可热更新监控与破坏性擦除插件）
* **活跃时间与地区**：2020 年首次披露（Operation Poisoned News），2020-12 至 2022-10-26 发现 iOS Core v7.7.1 / v7.9.0 / v7.9.1 活跃部署，2024 年 4 月（Huntress 披露 macOS x86_64 变体）及 2024 年 10 月（ThreatFabric 披露 iOS v7.9.0 与破坏插件），2025-02 持续捕获独立 `.framework` 模块 · 香港、中国内地及南亚（疑似印度上传样本）等区域目标；ThreatFabric 从泄漏 C2 后端发现 15 名独立受害者记录（其中 8 台为感染 Core v7.9.0 的 iOS 设备，3 台绑定香港手机号、3 台绑定中国内地手机号，7 台曾连接热点 `Haso_618_5G`）
* **涉事软件与样本**：
  * **恶意家族与跨端矩阵**：`LightSpy`（iOS Core v7.9.0 / macOS x86_64 变体 / Android `WyrmSpy`；部分早期分析关联至 APT41，开发者工程路径含 `air`、`mac`、`test` 及姓名字段 `Nengfeng Zhu`）
  * **核心漏洞链与越狱组件**：iOS Safari WebKit RCE 漏洞 **CVE-2020-9802** + 缓解绕过 **CVE-2020-9870**、**CVE-2020-9910**（含 `index.html`、`offsets.js`、`device.js`、`binary.js`、`primitives130401.js`、`wrapper.js`、`gadget.js`）；内核提权漏洞 **CVE-2020-3837**（复用开源 `time_waste` 越狱利用及 `Odyssey`/`Taurine`/`jelbrekLib` 代码库，释放 `amfidebilitate`、`jbexec`、`jailbreakd`、`loadJailbreakd`）
  * **核心加载器与持久化路径**：伪装图片的一阶段二进制 `20012001330.png` / `20012001241.png`；二阶段加载器 `bb`（`FrameworkLoader` / `ircloader`）；iOS 核心归档 `light.framework.zip`（含 `light`、`libcynject.dylib`、`test`、`signcert.p12`、`b.plist`、`launchctl`，工作目录 `/var/containers/Bundle/AppleAppLit/` 与 `/var/containers/Bundle/jb13/`）；macOS 加载器与核心 `C40F0D27`（驻留 `/Users/Shared/update.app/Contents`，互斥锁 `/Users/Shared/irc.pid`）；本地 SQLite 状态库 `light.db`
  * **签名证书**：iOS 二进制与越狱组件使用 `"yujing zhang (VG6JHJ2J8L)"` 及随包内嵌证书 `"jiu de (DQF6PC5T2P)"`（`signcert.p12`）；macOS 关联插件 `libAudioRecorder` 携带 `"Apple Development: 739771064@qq.com (2865Y236R4)"`，核心 `C40F0D27 2` 使用 adhoc 签名 `libframework-5555494466a51b65be333f7f8cbcf1fdff02bd0d`
  * **C2 基础设施**：5 台 iOS/跨端控制服务器 `103.27.109[.]217`（同时托管 macOS 与 Android 变体，端口 `52202`、后台面板端口 `3458`/`53501`，魔数路径 `/963852741/`，WebSocket 通信端口 `51200`）、`103.43.17[.]99`、`103.27.109[.]28`、`43.248.136[.]110`、`222.219.183[.]84`
  * **关联本地样本（SHA-256）**：`a838217a35a4393d173b44122a9e387caf900698e156b66109565a5f58a2496a`（`PushMessage.framework.zip`）、`59d1a108b96ac3f2e881f75b99fc2c32b811000287ebd10aa1c5ae070d2873fa`（`ShellCommand.framework.zip`）、`1e7a99e065735a7f4c871b185c12a1328acea4233240e7642a08e0f1042a80c7`（`BrowserDelete.framework.zip`）、`0f66a4daba647486d2c9d838592cba298df2dbf38f2008b6571af8a562bc306c`（macOS 核心 `0f66a4da_C40F0D27 2`），分别归档于 `样本总库_All_Samples/05_APT与其他_APT_and_Other/iOS/` 与 `macOS/malicious_samples/`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（本地新闻水坑网页嵌入漏洞触发链接）

* **行为序列与强迫交互**：
  1. 与 2020 年「Poisoned News」行动一脉相承，LightSpy 攻击链依托水坑攻击（Watering hole）或专门构造的伪装网页，将指向攻击者服务器的漏洞触发 URL 嵌入正常网页或新闻链接中。
  2. 一旦目标设备使用受影响版本（iPhone 6 至 iPhone X，运行 iOS 12.0–12.4.1 或 iOS 13.0–13.3）的 Safari 浏览器点击访问包含恶意跳转的页面，请求即按系统版本分流至 `hxxp://103.27.109[.]217:52202/963852741/ios/IOS123-133/index.html` 或 `/ios/ios120-122/index.html`（macOS 与 Android 变体同样共用特征路径魔数 `963852741`）。
* **真实诱骗原话 / 界面文案**：原文未披露水坑页面具体逐字诱饵文案（ThreatFabric 报告指出攻击链依赖受害者自行访问嵌入了第一阶段漏洞利用 URL 的合法或特制网页）。

#### 阶段 2：浏览器漏洞静默触发与伪装图片二进制落地

* **行为序列与强迫交互**：
  1. 目标设备加载 `index.html` 后，页面随即调度 `offsets.js`、`device.js`、`binary.js`、`primitives130401.js`、`wrapper.js` 与 `gadget.js` 组合利用 Safari WebKit 远程代码执行漏洞 **CVE-2020-9802** 及缓解绕过漏洞 **CVE-2020-9870 / CVE-2020-9910**，全程无需受害者点击任何下载或安装确认框。
  2. 漏洞脚本读取 `currentdevice.os.version` 判断系统版本：iOS 13 及以上拉取伪装成图片后缀 `.png` 的 Mach-O 可执行文件 `20012001330.png`，iOS 13 以下则拉取 `20012001241.png`，将其读入 `Uint8Array` 后在设备端落地执行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向用户的界面提示文案（以下为漏洞页面 `index.html` 静默校验版本并加载伪装 `.png` Mach-O 载荷的源码截图）。

![阶段 2 实景（报告原图）：LightSpy 漏洞页面 index.html 按 iOS 系统版本分流拉取伪装为 .png 后缀的 Mach-O 二进制载荷](../assets/report_screenshots/p5_apt/www-threatfabric-com-6f20f00362_053a4209.png)

#### 阶段 3：内核越狱提权、系统进程注入与持久化加载

* **行为序列与强迫交互**：
  1. **一阶段越狱（`20012001330.png`）**：利用公开 `time_waste` 漏洞（**CVE-2020-3837**）突破沙箱并获取内核权限；同时从自身偏移 `0x560d8` 解密 `0x340` 字节 URL 配置（XOR 链算法），下载 `amfidebilitate`（`aaa13`）、`jbexec`（`eee`）、二阶段加载器 `bb`（`FrameworkLoader`）、`launchctl`（`cc`）及开机自启配置 `b.plist`。
  2. **二阶段加载（`FrameworkLoader` / `bb`）**：使用硬编码密钥 `3e2717e8b3873b29` 进行 AES-ECB 解密得到 C2 配置，调用来自开源越狱库 `jelbrekLib` 的 `_inject` 与 `trustBin` 将载荷加入系统信任白名单，并从 C2 拉取 `version.json` 与 `plugins/manifest.json`，随后以 `dlopen` 启动 Core 的 `-[MainA start:ipaddr:port:param:]`。
  3. **三阶段 Core 驻留与进程注入（`light.framework.zip`）**：Core 先检测 `Baidu.com` 连通性，在 `/var/containers/Bundle/AppleAppLit/` 建立 `log`、`database`、`plugins`、`private`、`resources` 五个子目录并初始化数据库 `light.db`（内含 `t_config`、`t_plugin`、`t_transport_control`、`t_command_plan`、`t_command_record`、`t_dormant_control` 六张表实现休眠调度与按 Wi-Fi/蜂窝网络分流策略）；同时执行辅助程序 `test` 将包含音视频采集能力的 `libcynject.dylib` 注入 `SpringBoard` 系统进程，并在本地监听 `9600`（`0x2580`）端口供后续插件通过 WebSocket 通信调用。
  4. **macOS 同源链路（Huntress 披露）**：x86_64 投放器检查 `/Users/Shared/irc.pid` 防多开，以相同 AES 密钥 `3e2717e8b3873b29` 解密末尾 `0x1d0` 字节获取安装路径 `/Users/Shared/update.app/Contents`、`macmanifest.json`、`macversion.json` 及主控 `103.27.109[.]217:51200`，再以滚动 XOR 解密核心动态库 `C40F0D27`（仅返回固定屏幕尺寸 `"13.3 inches"`，跳过 IMSI/IMEI 采集）与 10 个 macOS 监控 dylib。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段界面文案（核心与越狱组件均在后台静默运行；其中 `PushMessage` 插件在阶段 4 具备主动弹出伪造系统提示窗的能力）。

#### 阶段 4：全栈监控窃密、伪造推送弹窗与破坏性数据擦除

* **行为序列与强迫交互**：
  1. **21 项高敏监控与社交数据收割**：Core 通过 WebSocket 长连接收指令，按需下发并执行多达 28 个插件（另一组 C2 部署 17–18 个），完整覆盖：通讯录/通话记录/短信读取与代发（`BaseInfo`）、浏览器历史（`Browser`）、前后摄像头静默连拍（`cameramodule`）、环境与通话录音（`EnvironmentalRecording`）、文件管理（`FileManage`）、钥匙串凭据（`KeyChain`）、局域网设备扫描（`landevices`）、精确定位（`Location`，含中国专属坐标系换算）、截屏（`Screen_cap`）、远程 Shell（`ShellCommand`）、已装应用与进程（`SoftInfo`）、Wi-Fi 列表（`WifiList`），以及专项解析 Line（`ios_line`）、Telegram（`ios_telegram`）、微信（`ios_wechat`）、WhatsApp（`ios_whatsapp`）、QQ（`ios_qq`）及网易邮箱大师（`ios_mail`，按 Bundle ID `com.netease.mailmaster` 查询 `contacts.db` 与 `ghmail.db`）。
  2. **主动伪造推送/弹窗诱骗（`PushMessage` 插件）**：插件开放本地端口 `8087` 连接 Core 的 `9600` 端口，将攻击者下发的指定文本与钓鱼 URL 传给 `libcynject.dylib` 的 `pushwindowd` 函数，直接在受害者 iPhone 屏幕上调用系统 API 弹出带 `"OK"` 按钮的伪造通知/告警对话框诱导交互或点击链接。
  3. **7 项反取证与破坏性擦除收尾**：攻击者在测试、撤离或实施破坏时可调用专属擦除/瘫痪插件：
     * `Bootdestroy`：加载 `zt.dylib` 并查找 `zt` 符号，派生 Shell 执行 `/usr/sbin/nvram auto-boot=false` 使设备无法正常启动；
     * `DeleteKernelFile`（内部代号 `"Paralysis"`）：将 `/usr/sbin/wifid` 重命名为 `/usr/sbin/__wifid` 并强制结束 `wifid` 进程导致设备冻结与断网；
     * `DeleteSpring`：导致设备系统界面冻结；
     * `BrowserDelete`、`ContactDelete`、`SMSDelete`、`AppDelete`、`MediaDelete`、`WifiDelete`：分别精准清除浏览器历史书签（抹除水坑访问溯源线索）、指定联系人、指定短信、即时通讯应用数据、媒体文件及 Wi-Fi 配置文件。
* **真实诱骗原话 / 界面文案**：

> **【`PushMessage` 伪造本地告警弹窗机制（ThreatFabric 2024）】**
> * Core 模块的 `pushwindowd` 函数根据 C2 指令直接在端侧弹出系统样式提醒弹窗，显示攻击者指定的文本与 URL，并提供 `"OK"` 确认按钮（`"create an alert window using iOS API with the specified text and button with text 'OK'"`）。

---

### 真实样本静态逆向与代码对抗特征

* **iOS 与 macOS 共同配置解密与滚动 XOR 算法（ThreatFabric / Huntress）**：
  * **配置块 AES-ECB 静态密钥**：iOS `FrameworkLoader`（`bb`）与 macOS 加载器（`afd03337...` 末尾 `0x1d0` 字节）均采用相同静态密钥 `3e2717e8b3873b29`。
  * **macOS 核心与插件 `_XorDecodeFile` 滚动 XOR 解密逻辑**：
    ```python
    xor_key = 0x5A
    xor_increment = 0xC
    decoded_data = bytearray()
    for byte in data:
        decoded_byte = byte ^ xor_key
        xor_key = (xor_key + byte + xor_increment) & 0xFF
        xor_increment = (xor_increment + 6) & 0xFF
        decoded_data.append(decoded_byte)
    ```
* **破坏性插件关键命令与源码工程指纹（ThreatFabric / Huntress）**：
  * `Bootdestroy`（`zt.dylib`）：`/usr/sbin/nvram auto-boot=false`
  * `DeleteKernelFile`（`"Paralysis"`）：重命名 `/usr/sbin/wifid` -> `/usr/sbin/__wifid` 并杀掉 `wifid` 进程。
  * **开发者构建路径残留**：iOS/macOS 二进制明文暴露开发用户名 `air`、`mac`、`test` 及路径 `/Users/air/work/znf_ios/ios/`、`/Users/air/work/F_Warehouse/mac/new_plugins/...`、`/Users/mac/dev/iosmm/`，并在插件内嵌头文件保留 Xcode 语言环境（English / Chinese）与机构名 `Nengfeng Zhu`、`Adobe` 等字段。
* **关联本地实样结构与符号实证（实盘字节核验）**：
  * **`PushMessage.framework.zip`（`a838217a...`，`200,200` B）**：含 31 个解包成员，内嵌 `Info.plist`（747 B，`CFBundleIdentifier=com.PushMessage`、`CFBundlePackageType=FMWK`、`MinimumOSVersion=11.0`、`CFBundleSupportedPlatforms=iPhoneOS`、`UIDeviceFamily=1` arm64）、`_CodeSignature/CodeResources` 清单、15 个 CocoaLumberjack 头文件与 CocoaAsyncSocket 说明文档 `Documentation.html`。
  * **`ShellCommand.framework.zip`（`59d1a108...`，`1,297,070` B）**：含 30 个解包成员，除 `ShellCommand.framework` 主二进制外，同时捆绑 `bin/12` 与 `bin/13` 两套完整 Unix 命令行工具（`cat`、`touch`、`chgrp`、`uname`、`kill`、`ps`、`mkdir`、`mv`、`ls`、`cp`、`chown`）；实测 `bin/13/ps`（Mach-O `cffaedfe`，`85,648` B）携带完整 Apple 证书链及签名 **`iPhone Distribution: jiu de (DQF6PC5T2P)`**，与 ThreatFabric 报告中越狱包内嵌的 `signcert.p12`（`jiu de (DQF6PC5T2P)`）完全吻合；`bin/12/kill` 含 `get-task-allow` 与 `keychain-access-groups` 权限键。
  * **`BrowserDelete.framework.zip`（`1e7a99e0...`，`81,971` B）**：含 30 个解包成员，`Info.plist`（759 B）显示默认开发包名 `CFBundleIdentifier=com.example.BrowserDelete`（`MinimumOSVersion=12.1`、`DTXcode=1230`、arm64）及 CocoaLumberjack 头文件。
  * **macOS 核心加载器 `0f66a4da_C40F0D27 2`（`0f66a4da...`，`1,252,656` B）**：归档 `LightSpy.zip` 解包共 15 项（含 `libKeyChains`、`libAudioRecorder`、`libBrowserHistory`、`libCameraShot`、`libWifiList`、`libShellCommand` 等插件；其中 `libAudioRecorder` 携带 `Apple Development: 739771064@qq.com (2865Y236R4)` 签名证书）。核心 Mach-O（`cffaedfe`）使用 adhoc 签名 `libframework-5555494466a51b65be333f7f8cbcf1fdff02bd0d` 伪装系统框架命名，明文导入 `_SecItemCopyMatching`、`_SecItemAdd`、`_sqlite3_*`、`_CFNetworkCopySystemProxySettings`、`CoreWLAN`、`_popen` 及 `_OBJC_CLASS_$_NSTask`，保留 Objective-C 方法 `+[DeviceID getKeychainQuery:]`、`getDeviceIDInKeychain`、`webSocket:didFailWithError:`、`uploadLogFile:`、`uploadPluginVersion:`、`updateDormantConfig:`、`forceUpdatePligin:` 及 `SocketRocketUtility.ExecBody` 等全套符号。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ThreatFabric: LightSpy Implant for iOS](https://www.threatfabric.com/blogs/lightspy-implant-for-ios)
  * [Huntress: LightSpy Variant Targeting macOS](https://www.huntress.com/blog/lightspy-malware-variant-targeting-macos)
* **真实下载样本**：
  * [MalwareBazaar: a838217a35a4393d173b44122a9e387caf900698e156b66109565a5f58a2496a](https://bazaar.abuse.ch/sample/a838217a35a4393d173b44122a9e387caf900698e156b66109565a5f58a2496a/) | SHA-256: `a838217a35a4393d173b44122a9e387caf900698e156b66109565a5f58a2496a` (`PushMessage.framework.zip`, `LightSpy-APT`) | 本地归档: `样本总库_All_Samples/05_APT与其他_APT_and_Other/iOS/malicious_samples/raw_archives/LightSpy-APT_a838217a35a4_a838217a35a4393d173b44122a9e387caf900698e156b66109565a5f58a2496a.zip` ; `样本总库_All_Samples/05_APT与其他_APT_and_Other/iOS/malicious_samples/payloads/LightSpy-APT_a838217a35a4393d.zip`
  * [MalwareBazaar: 59d1a108b96ac3f2e881f75b99fc2c32b811000287ebd10aa1c5ae070d2873fa](https://bazaar.abuse.ch/sample/59d1a108b96ac3f2e881f75b99fc2c32b811000287ebd10aa1c5ae070d2873fa/) | SHA-256: `59d1a108b96ac3f2e881f75b99fc2c32b811000287ebd10aa1c5ae070d2873fa` (`ShellCommand.framework.zip`, `LightSpy-APT`) | 本地归档: `样本总库_All_Samples/05_APT与其他_APT_and_Other/iOS/malicious_samples/raw_archives/LightSpy-APT_59d1a108b96a_59d1a108b96ac3f2e881f75b99fc2c32b811000287ebd10aa1c5ae070d2873fa.zip` ; `样本总库_All_Samples/05_APT与其他_APT_and_Other/iOS/malicious_samples/payloads/LightSpy-APT_59d1a108b96ac3f2.zip`
  * [MalwareBazaar: 1e7a99e065735a7f4c871b185c12a1328acea4233240e7642a08e0f1042a80c7](https://bazaar.abuse.ch/sample/1e7a99e065735a7f4c871b185c12a1328acea4233240e7642a08e0f1042a80c7/) | SHA-256: `1e7a99e065735a7f4c871b185c12a1328acea4233240e7642a08e0f1042a80c7` (`BrowserDelete.framework.zip`, `LightSpy`) | 本地归档: `样本总库_All_Samples/05_APT与其他_APT_and_Other/iOS/malicious_samples/raw_archives/LightSpy_1e7a99e06573_1e7a99e065735a7f4c871b185c12a1328acea4233240e7642a08e0f1042a80c7.zip` ; `样本总库_All_Samples/05_APT与其他_APT_and_Other/iOS/malicious_samples/payloads/LightSpy_1e7a99e065735a7f.zip`
  * [MalwareBazaar: 0f66a4daba647486d2c9d838592cba298df2dbf38f2008b6571af8a562bc306c](https://bazaar.abuse.ch/sample/0f66a4daba647486d2c9d838592cba298df2dbf38f2008b6571af8a562bc306c/) | SHA-256: `0f66a4daba647486d2c9d838592cba298df2dbf38f2008b6571af8a562bc306c` (`LightSpy.zip` / `0f66a4da_C40F0D27 2`, `LightSpy`) | 本地归档: `样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/LightSpy_0f66a4daba64_LightSpy.zip` ; `样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/LightSpy_0f66a4daba647486.bin`
