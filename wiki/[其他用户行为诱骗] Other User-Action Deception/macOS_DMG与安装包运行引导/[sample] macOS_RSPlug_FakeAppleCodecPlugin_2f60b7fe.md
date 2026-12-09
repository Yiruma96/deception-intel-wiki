# [sample] macOS OSX.RSPlug 假视频解码插件伪造 com.apple 标识与苹果版权并劫持 DNS 实样

* **攻击类型**：高危权限诱导 · 假冒视频/Flash 解码插件安装诱骗、系统标识仿冒与 `postinstall` 脚本篡改 DNS 劫持
* **活跃时间与地区**：macOS 历史上首个大规模 DNS 劫持木马家族（档案记录包含 2006 年苹果版权伪造声明，Objective-See 公开恶意样本库收录） · 全球范围（macOS 桌面端） · 解包核心插件载荷体积 `24,584` 字节（约 24.5 KB）
* **涉事软件与样本**：
  * **恶意家族**：`OSX.RSPlug`
  * **归档内插件路径与文件名**：`RSPlug/A/Library/Internet Plug-Ins/Mozillaplug.plugin/Contents/MacOS/VerifiedDownloadPlugin`
  * **伪造身份标识（归档档案记录）**：`CFBundleIdentifier = com.apple.verifieddownloadplugin`、显示名 `Verified RaaaoveSupa Plugin`、伪造版权 `Copyright © 2006 Apple Computer Inc.`
  * **二进制形态与签名**：Universal Fat Mach-O（`i386` + `ppc` 双架构，`magic = cafebabe00000002`），`signed = false`（无代码签名证书与 Entitlements）
  * **主载荷 SHA-256**：`2f60b7fe247ae87f2bace382d9ca08e5d67d6fdc426cd47b8469e758049db054`
  * **归档包 SHA-256**：`8a8fdadd483e16b31c6180439db9479cd0622e41720a13566b61ecc103420712`（`RSPlug.zip`）
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/OSX.RSPlug_2f60b7fe247a_RSPlug.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/OSX.RSPlug_2f60b7fe247ae87f.bin`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪造流媒体/浏览器插件过期页面诱导下载安装器

* **行为序列与强迫交互**：
  1. 受害者访问伪造视频网站或流媒体页面时，网页弹出仿冒系统或浏览器组件的告警提示，谎称「缺少视频解码器」或「Adobe Flash Player 缺乏最新安全更新，无法继续播放」。
  2. 页面诱导用户点击升级/下载按钮，获取伪装为官方插件安装包的 `OSX.RSPlug` 恶意载体（内含 `Mozillaplug.plugin` 与 `VerifiedDownloadPlugin`）。
* **真实诱骗原话 / 界面文案**：

> **【同家族参考诱骗文案（非本样本剥离后二进制直接提取）】**
> * 「此视频需要安装解码器才能继续播放 / `"To play this video, you need to install the Apple Video Codec"`」（按钮高亮「安装 / Install」，弱化「以后 / Later」，安装完成后提示「请重启播放器」）

![阶段 1 实景（本机实拍 · 同行为序列参照）：网页弹出伪造 Adobe Flash Player 过期更新窗口，提示缺少最新安全更新在下载前无法使用，右下角附带 REQUIRED 更新横幅及 Download 按钮](../../assets/samples/macos/ref_lab_objsee_flash_dmg_lure.png)

#### 阶段 2：伪造 `com.apple.*` 系统身份与授权变更诱导

* **行为序列与强迫交互**：
  1. 恶意安装包与内部插件公然在包配置中伪造苹果官方标识（档案记录 `CFBundleIdentifier = com.apple.verifieddownloadplugin` 与 `Copyright © 2006 Apple Computer Inc.`），以系统级媒体/网络组件「马甲」隐藏恶意性质。
  2. 整个插件二进制未携带任何有效代码签名（`signed = false`）；在安装执行环节借助高仿系统服务命名与系统授权提示，诱导用户输入管理员密码确认变更或放行无签名组件，并提示重启浏览器/播放器以「生效」。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 借助仿冒 Apple QuickTime / 系统视频解码器界面与苹果版权页脚伪装官方组件，在安装完成或授权阶段提示用户确认权限并「重启播放器/浏览器」使插件生效。

![阶段 2 实景（本机实拍 · 同行为序列参照）：macOS 系统管理员授权弹窗（图中以高仿 `com.apple.audio.driver2` 请求更改为例，提示输入密码允许此操作）](../../assets/samples/macos/ref_lab_objsee_coldroot_daemon_auth.png)

![阶段 2 延伸实景（本机实拍 · 同行为序列参照）：系统设置「Security & Privacy → Privacy → Accessibility」列表，展示冒充 `com.apple.*` 命名的进程获取控制权示例](../../assets/samples/macos/ref_lab_objsee_coldroot_tcc_accessibility.png)

#### 阶段 3：`postinstall` 脚本静默篡改 DNS 并自毁痕迹

* **行为序列与强迫交互**：
  1. 安装包获得执行权限后，其内附仅 4 行的 `postinstall` 脚本随即执行 `/usr/bin/perl "$path/sendreq"`，篡改受害主机的系统 DNS 配置（以及部分变种中的代理设置）。
  2. 脚本在完成 DNS 劫持修改后立即执行 `rm -rf` 删除安装脚本与临时文件痕迹，同时 `VerifiedDownloadPlugin` 插件本身在系统中静默潜伏，将受害者后续网页流量持续劫持至恶意广告或钓鱼/二次投放站点。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Universal Fat Mach-O 结构与符号剥离特征**：
  * 本地解包落盘的独立载荷 `VerifiedDownloadPlugin` 大小为 `24,584` 字节，文件头魔数为 `cafebabe00000002`，确认为包含 `i386` 与 `ppc` 双架构的 Universal Fat Mach-O 二进制。
  * 代码签名状态为 `signed = false`，无证书链与 Entitlements；符号表与字符串已被完全剥离（`sym_count = 0`、`api_symbols = []`、`objc_classes = []`、`objc_methods = []`），仅保留链接系统基础框架 `AppKit` 与 `Foundation`。
* **归档元信息与 `postinstall` 阅后即焚对抗特征（`RSPlug.zip` 档案记录）**：
  * 归档内插件路径为 `RSPlug/A/Library/Internet Plug-Ins/Mozillaplug.plugin/Contents/MacOS/VerifiedDownloadPlugin`。
  * `Info.plist` 中同时出现伪造官方标识 `CFBundleIdentifier = com.apple.verifieddownloadplugin`、`Copyright © 2006 Apple Computer Inc.` 与拼写异常的显示名称 `Verified RaaaoveSupa Plugin`（`LSUIElement = None`）。
  * 安装后脚本 `postinstall` 仅 4 行，核心调用 `/usr/bin/perl "$path/sendreq"` 篡改 DNS 后立刻执行 `rm -rf` 清除脚本自身与落地痕迹。
* **静态分析边界说明**：
  * 本地字节实证直接证实了 `VerifiedDownloadPlugin` 的 `24,584` 字节 `i386/ppc` 无签名 Fat Mach-O 结构及符号/字符串全剥离状态；而 `Info.plist` 伪造字段、4 行 `postinstall` Perl 脚本与 DNS 劫持细节源于 `RSPlug.zip` 归档及 `OSX.RSPlug` 家族历史分析记录，无法直接从已剥离符号的裸插件二进制中反编译复现。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：本篇为本地归档恶意实样深度静态逆向分析档案，无独立外部网页报告。
* **真实下载样本**：
  * **主载荷 SHA-256**：`2f60b7fe247ae87f2bace382d9ca08e5d67d6fdc426cd47b8469e758049db054`
  * **归档包 SHA-256**：`8a8fdadd483e16b31c6180439db9479cd0622e41720a13566b61ecc103420712`（来源池：`ObjectiveSee_Local`）
  * **样本总库路径**：
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/OSX.RSPlug_2f60b7fe247a_RSPlug.zip`
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/OSX.RSPlug_2f60b7fe247ae87f.bin`
  * **本地解包与原始归档路径**：
    * [VerifiedDownloadPlugin](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/2f60b7fe247ae87f/VerifiedDownloadPlugin)（`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\2f60b7fe247ae87f\VerifiedDownloadPlugin`）
    * [RSPlug.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/RSPlug.zip)（`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\RSPlug.zip`，解压密码 `infect3d`）
