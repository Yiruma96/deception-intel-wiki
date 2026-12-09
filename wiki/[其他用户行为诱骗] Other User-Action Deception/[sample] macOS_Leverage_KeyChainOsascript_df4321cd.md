# [sample] macOS Leverage（FlashyComposer）REALbasic 间谍木马钥匙串访问、osascript 登录项与 LaunchAgents 驻留实样（df4321cd）

* **攻击类型**：macOS 社会工程伪装投递与隐蔽持久化间谍木马（`OSX.Leverage` / `FlashyComposer`） · 图像/文档诱饵开启 + `LaunchAgents` 与 `System Events` 双重自启 + 钥匙串枚举及远程 TCP 控制
* **活跃时间与地区**：早期在野披露家族（AlienVault 与 Intego 联合分析，Objective-See 样本归档收录）；原样本档案未披露具体受害国家/地区、实际感染量与涉案金额等定量指标
* **涉事软件与样本**：
  * **恶意家族 / 归档命名**：`OSX.Leverage`（`FlashyComposer`）；Objective-See 归档包内含 `Leverage.A/Leverage`（`2,238,993` 字节，主样本）与 `Leverage.C/flashyComposer`（`2,131,776` 字节）
  * **样本形态与签名状态**：32 位 i386 Mach-O（魔数 `0xcefaedfe`，基于 REALbasic 框架构建，链接 `@executable_path/../Frameworks/rbframework.dylib`）；**未签名**（`signed=false`、`adhoc=false`，无开发者证书、无 entitlements）
  * **诱饵与落盘路径**：诱饵图片路径线索 `/DSC00117.jpg`；持久化释放应用 `/Users/Shared/UserEvent.app`（`Contents/MacOS/UserEvent`）与 `~/Library/LaunchAgents/UserEvent.System.plist`（Label：`UserEvent.System`）；源码/打包阶段残留路径 `,Macintosh HD:Users:Shared:up.zip`、`,Macintosh HD:Users:alex:Desktop:Calendar.zip`
  * **硬编码外联域名（已去活）**：`servicesmsc[.]sytes[.]net`（结合 REALbasic `EasyTCPSocket` / `Window1.Server` 通信组件）
  * **高敏行为能力（字节实证）**：`KeyChain` / `KeyChainItem` 钥匙串读写与口令解锁、`osascript` 枚举与增删隐藏登录项及读取/设置输入音量、`LaunchAgents` 持久化与宿主硬件环境指纹采集
  * **SHA-256 哈希**：
    * 主样本 `Leverage`：`df4321cdbb22515b778b258bddbedb7d8dc8005e333b6a76be9bd9c0e54b3b17`
    * 同归档变体 `flashyComposer`：`58509ec67ce9a271bf4a1ec3cad3a37bb666c1df4cc90f16db7038982b57dcf1`
    * Objective-See 加密归档 `Leverage (FlashyComposer).zip`（`1,113,945` 字节）：`f3f3e96830c5ba41c52e4b9c98ffbbc80d88b76ed17438ba8485b16ffe87ad52`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/OSX.Leverage_df4321cdbb22_Leverage (FlashyComposer).zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/OSX.Leverage_df4321cdbb22515b.bin`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装多媒体/文档载体投递与诱饵文件开启

* **行为序列与强迫交互**：
  1. 攻击者将 2.23 MB 未签名 32 位 Mach-O 样本（归档名 `Leverage` / `FlashyComposer`，源码残留 `Calendar.zip`、`up.zip` 等归档痕迹）作为常规文件投递给目标 macOS 用户。
  2. 用户双击触发后，样本不弹出任何伪造系统密码框或权限授权弹窗，而是通过调用 `open ` 与 `/DSC00117.jpg` 等路径线索展示图像诱饵以降低受害者戒心，同时在后台进入植入与驻留阶段（注：本单包二进制内未直接嵌入前端欺骗对话框明文，前端界面由 REALbasic 运行时管理）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：复制应用至共享目录并建立 `LaunchAgents` 与登录项双重持久化

* **行为序列与强迫交互**：
  1. 样本执行 `ditto` 将自身或载荷包复制到 `/Users/Shared/UserEvent.app`，并移除 `/Users/Shared/UserEvent.app/Contents/Resources/UserEvent.icns` 图标资源以减少桌面可视化暴露。
  2. 紧接着创建 `~/Library/LaunchAgents` 目录，向 `~/Library/LaunchAgents/UserEvent.System.plist` 写入开机自启配置（设置 `Label` 为 `UserEvent.System`、`RunAtLoad=true`、`KeepAlive=true`，执行程序指向 `/Users/Shared/UserEvent.app/Contents/MacOS/UserEvent`），并调用 `launchctl load ~/Library/LaunchAgents/UserEvent.System.plist` 立即加载生效。
  3. 同时，样本调用 `osascript` 驱动 `System Events` 枚举当前所有登录项的名称、路径与隐藏属性（`hidden of every login item`），删除指定旧登录项并追加隐藏登录项（`with properties {path:..., hidden:true} at end`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：主机环境指纹采集、钥匙串枚举与远程 TCP 控制

* **行为序列与强迫交互**：
  1. 样本通过 REALbasic `Shell.Execute` 串联多条原生命令行探测宿主环境：包括当前用户（`whoami`、`logname`）、运行进程（`ps -x | awk '{print $1, $4}'`）、设备型号与硬件序列号（`ioreg -l | grep "product-name"` 与 `IOPlatformSerialNumber`）、系统版本（`sw_vers`）、物理内存（`sysctl -n hw.memsize`）与磁盘容量（`df -hl | grep 'disk0s2'`）。
  2. 在能力接口层，二进制编译有完整的 REALbasic `KeyChain` 与 `KeyChainItem` 操作符号（含 `FindPassword`、`Unlock`、`Lock`、`AddPassword` 及条目属性 `ServiceName`、`AccountName`、`Label`、`Comment` 的读写），可对本地钥匙串凭据执行枚举与读写；同时借助 `osascript` 查询并修改系统输入音量（`input volume of (get volume settings)` / `set volume input volume`），配合 `tar czvf` 归档及 `EasyTCPSocket` / `Window1.Server` 回连 `servicesmsc[.]sytes[.]net` 接收远控指令（注：具体屏幕监控与外传协议交互细节因 REALbasic 运行时编译剥离未在静态明文中完全显露）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **REALbasic 跨框架打包特征**：
  * 主样本 `OSX.Leverage_df4321cdbb22515b.bin` 体积达 `2,238,993` 字节，链接 `@executable_path/../Frameworks/rbframework.dylib`，引入大量 REALbasic 框架类与 GUI 控件符号，冲淡传统小体积 C 后门特征；静态二进制不含任何代码签名或 `Entitlements`，也未出现 `display dialog` / `NSAlert` 伪造系统密码框文本。
* **本地实样直接提取的 `LaunchAgents` 驻留与 `osascript` 控制指令**：
  ```bash
  mkdir ~/Library/LaunchAgents
  echo '<?xml version="1.0" encoding="UTF-8"?><!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd"><plist version="1.0"><dict><key>RunAtLoad</key><true/><key>KeepAlive</key><true/><key>Label</key><string>UserEvent.System</string><key>ProgramArguments</key><array><string>/Users/Shared/UserEvent.app/Contents/MacOS/UserEvent</string></array></dict></plist>' > ~/Library/LaunchAgents/UserEvent.System.plist
  launchctl load ~/Library/LaunchAgents/UserEvent.System.plist
  ```
  ```applescript
  osascript -e 'tell application "System Events" to get the hidden of every login item'
  osascript -e 'tell application "System Events" to get the name of every login item'
  osascript -e 'tell application "System Events" to get the path of every login item'
  osascript -e 'tell application "System Events" to make new login item with properties {path:..., hidden:true} at end'
  osascript -e 'input volume of (get volume settings)'
  ```
* **关键符号与网络 IOC 锚点（已去活）**：
  * 钥匙串接口符号：`_KeyChain.FindPassword%s%o<KeyChain>&o<KeyChainItem>`、`_KeyChain.Unlock%%o<KeyChain>s`、`_KeyChain.AddPassword%%o<KeyChain>o<KeyChainItem>s`、`_KeyChainItem.ServiceName.Get/Set`、`_KeyChainItem.AccountName.Get/Set`、`_KeyChainItem.Label.Get/Set`、`_KeyChainItem.Comment.Get/Set`
  * 网络通信组件与远控地址：`EasyTCPSocket`、`Window1.Server`、`Window1.TCPSocket1`、`Server_Connected`、`Server_ReceivedMessage`；硬编码域名字符串 `servicesmsc[.]sytes[.]net`

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无新增独立抓取网页正文（以下外部分析链接源自本地 Objective-See 归档内附 `readme.txt` 原文记录）：
    * [AlienVault Labs: OSX/Leverage.A Analysis](https://www.alienvault.com/blogs/labs-research/osx-leveragea-analysis)
    * [Intego Mac Security Blog: Apple Updates XProtect to Block New Leverage Malware Variant](https://www.intego.com/mac-security-blog/apple-updates-xprotect-to-block-new-leverage-malware-variant/)
* **真实下载样本**：
  * **来源池**：Objective-See 公开样本归档（密码 `infect3d`） · 主载荷 SHA-256：`df4321cdbb22515b778b258bddbedb7d8dc8005e333b6a76be9bd9c0e54b3b17`（同归档变体 `flashyComposer` SHA-256：`58509ec67ce9a271bf4a1ec3cad3a37bb666c1df4cc90f16db7038982b57dcf1`）
  * **本地样本总库原始归档**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/OSX.Leverage_df4321cdbb22_Leverage (FlashyComposer).zip`
  * **本地样本总库解包实样**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/OSX.Leverage_df4321cdbb22515b.bin`
  * **本地历史归档路径**：[Leverage](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/df4321cdbb22515b/Leverage)（原始归档：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\Leverage (FlashyComposer).zip`）
