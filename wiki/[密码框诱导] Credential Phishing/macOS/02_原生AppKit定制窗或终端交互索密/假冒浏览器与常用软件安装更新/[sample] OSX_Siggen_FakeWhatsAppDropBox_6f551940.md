# [sample] OSX_Siggen_FakeWhatsAppDropBox_6f551940（假 WhatsApp 应用包内藏 DropBox 执行体与远程开关窃密链）

* **攻击类型**：高危权限诱导 · 知名通信软件品牌仿冒、Dock 隐身运行（`LSUIElement`）、模态假报错接力真实管理员提权与脚本化信息窃取
* **活跃时间与地区**：历史在野样本（Objective-See 样本库收录）· 面向全球 macOS 用户 · 具体发案数、感染量与涉案金额未披露
* **涉事软件与样本**：
  * **伪装载体**：外层仿冒 WhatsApp 桌面版应用包（`WhatsAppService.app`），内层可执行体伪装命名为 `DropBox`（`Siggen/WhatsAppService.app/Contents/MacOS/DropBox`），`Info.plist` 元数据记录伪造 `CFBundleIdentifier=inc.dropbox.com`、`CFBundleName=DropBox`、`LSUIElement=True`
  * **恶意家族**：`OSX.Siggen`
  * **签名状态**：完全无签名（`signed=false`、`adhoc=false`、`certs=[]`、`entitlements=[]`）
  * **C2 / 远程开关与伴随脚本**：`Siggen/c.sh` 轮询 `hxxp://usb[.]mine[.]nu/p[.]php`；伴随 Python 窃密模块 `HEYgiNb.py` 与内嵌 `base64` 脚本
  * **高危权限与系统接口**：管理员提权（`STPrivilegedTask` + `_AuthorizationCreate` + `NSTask`）、`launchctl` 驻留守护、剪贴板/拖放操作（`URLFromPasteboard:` / `draggingPasteboard`）
  * **核心载荷哈希**：`6f551940380e2a4d4db3c9b25e85ef9d3c7628dbb60994b0ec066024cd355d45`（归档内路径 `Siggen/WhatsAppService.app/Contents/MacOS/DropBox`，109,464 字节，`x86_64` Mach-O）
  * **归档包哈希**：`6e7c3b518e0f501ae2c83431562ecbbe48f9cb3f764568142d96561f03361662`（`Siggen.zip`，归档元数据记录 `94,162` 字节，含 `15` 项）
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/OSX.Siggen_6f551940380e_Siggen.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/OSX.Siggen_6f551940380e2a4d.bin`（解包实样：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\6f551940380e2a4d\inner_extracted\6f551940_DropBox`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（仿冒 WhatsApp 桌面版投递）

* **行为序列与强迫交互**：
  1. 攻击者克隆 WhatsApp Desktop 品牌名称与图标，打包制作伪装的 `WhatsAppService.app` 捆绑包（置于 `Siggen.zip` 内），诱导需要安装或更新桌面端即时通讯软件的 macOS 用户下载侧载。
  2. 压缩包解包后，主执行文件实际命名为 `DropBox`，且 `Info.plist` 被配置为 `LSUIElement=True`（即 `LSUIElement=1`），使程序启动后在 Dock 程序坞中完全隐藏图标，不显示常规应用主窗口。
* **真实诱骗原话 / 界面文案**：原文未披露下载落地页具体诱导原文（通过仿冒 WhatsApp 官方品牌与图标建立第一层信任）。

![阶段 1 实景（序列实拍参照）：macOS 侧载与终端命令安装引导结合原生授权弹窗参照场景](../../../../assets/samples/macos/ref_lab_jamf_dev_terminal_installer.png)

#### 阶段 2：假借致命错误弹窗制造“缺少同步组件”恐慌

* **行为序列与强迫交互**：
  1. 由于主二进制无代码签名且无公证，首次运行在 Gatekeeper 环境下需经用户手动放行（如右键「打开」）。
  2. 启动后程序不呈现正常聊天主界面，而是直接调用 `Alerts` 类（`-[Alerts fatalAlert:subText:]` 与 `-[Alerts runModal]`）依托 `_OBJC_CLASS_$_NSAlert` 弹出原生模态报错框，按同家族参考形态以“应用无法打开 / 缺少 Dropbox 同步组件”为由迫使用户点击「修复」。
* **真实诱骗原话 / 界面文案**：

> **【同家族伪装报错弹窗（参考文案）】**
> * 标题：「WhatsApp 无法打开」
> * 正文：「应用程序缺少必要的附加组件（Dropbox 同步模块），需要修复后才能启动。」
> * 按钮：「修复」（单按钮强迫点击，无取消选项）

#### 阶段 3：接力触发系统原生管理员授权框完成提权

* **行为序列与强迫交互**：
  1. 用户点击「修复」后，恶意程序通过 `STPrivilegedTask` 封装 `_AuthorizationCreate` 拉起真正的 macOS 系统管理员授权框，并可借助 `-[STPrivilegedTask setPrompt:]` 定制提示语，诱导用户输入真实设备管理员口令。
  2. 在更广泛的权限级联序列中，此类仿冒系统组件流程还会进一步引导至「Security & Privacy → Accessibility」开启辅助控制，同时该二进制静态还链接了 `NSWorkspace` 与剪贴板接口（`URLFromPasteboard:` / `draggingPasteboard`）。
* **真实诱骗原话 / 界面文案**：

> **【同家族系统提权框提示（参考文案）】**
> * 「WhatsApp 需要管理员权限以完成修复」

![阶段 3 实景（序列实拍参照）：macOS 系统授权弹窗参照（锁图标旁提示系统服务请求更改，要求输入管理员密码允许操作）](../../../../assets/samples/macos/ref_lab_objsee_coldroot_daemon_auth.png)

![阶段 3 实景（序列实拍参照）：macOS「Security & Privacy → Privacy → Accessibility」辅助功能权限面板参照](../../../../assets/samples/macos/ref_lab_objsee_coldroot_tcc_accessibility.png)

#### 阶段 4：远程开关轮询、守护保活与 Python 窃密阶段投递

* **行为序列与强迫交互**：
  1. **特权落地与 `launchctl` 守卫**：获得管理员授权后经 `NSTask` 执行特权命令写入持久化组件；包内伴随脚本 `Siggen/c.sh` 通过 `launchctl list | grep -ic HEYgiNb` 检查驻留守护项是否存活。
  2. **远程指令轮询与窃密加载**：`Siggen/c.sh` 使用 `curl` 定期轮询 `hxxp://usb[.]mine[.]nu/p[.]php` 获取远程开关状态（检查 `'open'` 指令）；当条件满足时，通过 `echo` 解码脚本内嵌的 `base64` 字符串，释放并运行依赖 `urllib2`、`getpass`、`uuid`、`binascii` 的 Python 窃密脚本（归档内并列 `HEYgiNb.py`），收集主机标识、用户凭据及敏感数据并外传。

*(注：本地 Mach-O 符号表直接证实了 `Alerts` 模态弹窗、`STPrivilegedTask` + `_AuthorizationCreate` 提权、`NSTask`、`LSUIElement` 隐身特征，且磁盘实测了 `c.sh` 对 `hxxp://usb[.]mine[.]nu/p[.]php` 的轮询与 `base64` Python 窃密载荷；假报错弹窗的逐字中文文案与远程指令动态回连细节系结合同家族参考还原。)*

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 二进制画像与伪装结构**：
  * 核心执行体 `Siggen/WhatsAppService.app/Contents/MacOS/DropBox` 大小为 `109,464` 字节，Mach-O 魔数为 `0xcffaedfe`（64 位 `x86_64` 架构，`cputype 0x01000007`），无代码签名（`signed=false`、`adhoc=false`、`certs=[]`、`entitlements=[]`）。
  * 归档内元数据记录 `Info.plist` 设 `CFBundleIdentifier=inc.dropbox.com`、`CFBundleName=DropBox`、`LSUIElement=True`，与外层 `WhatsAppService.app` 形成跨品牌嵌套伪装。
* **Objective-C 界面与提权符号实证**：
  * 模态假报错类方法：`-[Alerts fatalAlert:subText:]`、`-[Alerts fatalAlert:subTextFormat:]`、`-[Alerts runModal]`、`_OBJC_CLASS_$_NSAlert`。
  * 管理员提权与命令执行：`STPrivilegedTask`（含 `-[STPrivilegedTask setPrompt:]`）、`_AuthorizationCreate`、`_OBJC_CLASS_$_NSTask`。
  * 系统与文件/剪贴板接口：`/System/Library/Frameworks/Security[.]framework/Versions/A/Security`、`writeToFile:atomically:encoding:error:`、`CFBundleName`、`NSWorkspace`、`URLFromPasteboard:`、`draggingPasteboard`。
* **伴随脚本 `c.sh` 远程开关与内嵌窃密阶段**：
  * `Siggen/c.sh` 实测通过 `curl` 请求 `hxxp://usb[.]mine[.]nu/p[.]php` 作为远程控制开关，并以 `launchctl list | grep -ic HEYgiNb` 校验守护进程状态。
  * 条件触发时解码内嵌 `base64` 载荷，还原为调用 `urllib2`、`getpass`、`uuid`、`binascii` 模块的 Python 窃密脚本（归档内含 `HEYgiNb.py`）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立新增外部网页报告（本篇基于本地 Objective-See 样本库实样静态逆向与既有家族行为档案重构）。
* **真实下载样本**：
  * 核心载荷 SHA-256：`6f551940380e2a4d4db3c9b25e85ef9d3c7628dbb60994b0ec066024cd355d45`（`Siggen/WhatsAppService.app/Contents/MacOS/DropBox`）
  * 归档包 SHA-256：`6e7c3b518e0f501ae2c83431562ecbbe48f9cb3f764568142d96561f03361662`（`Siggen.zip`）
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/OSX.Siggen_6f551940380e_Siggen.zip`；`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/OSX.Siggen_6f551940380e2a4d.bin`
  * 本地解包实样路径：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\6f551940380e2a4d\inner_extracted\6f551940_DropBox`
