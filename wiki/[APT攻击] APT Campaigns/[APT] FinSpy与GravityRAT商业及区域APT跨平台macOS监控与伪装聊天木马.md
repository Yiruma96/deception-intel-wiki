# [APT] FinSpy与GravityRAT商业及区域APT跨平台macOS监控与伪装聊天木马

* **攻击类型**：商业间谍监控套件系统服务伪装与内核级植入（FinSpy）及区域 APT 假冒加密通讯应用社会工程窃密（GravityRAT），并关联苹果生态模块化间谍插件套件
* **活跃时间与地区**：历史长期活跃（基于 Objective-See 与 MalwareBazaar 收录在野样本） · 跨平台定向监控目标（覆盖 macOS 与 iOS 终端） · 具体受害人数与涉案金额原始档案未披露
* **涉事软件与样本**：
  * **FinSpy（FinFisher）macOS 监控套件**：打包路径 `FinSpy/org.logind.ctp.archive/storage.framework/Contents/MacOS/logind`；伪装系统登录服务 `logind`，内含 `storage.framework/Contents/MacOS/logind`（64 位 Mach-O，魔数 `cffaedfe`，实测 `536,860` 字节，未签名且无证书/Entitlements，符号表剥离 `sym_count=1`，SHA-256：`1cf36a2d8a2206cb4758dcdbd0274f21e6f437079ea39772e821a32a76271d46`）、内核扩展 `logind.kext/Contents/MacOS/logind`（`20,392` 字节，SHA-256 前缀 `65c89525...1cce5`）、持久化配置 `logind.plist`、`7f.bundle`、`helper2`/`helper3`、`dataPkg` 及 `7FC.dat`/`AAC.dat`/`80C.dat` 等 23 个成员（归档包 `FinSpy.zip` 体积 `8,453,428` 字节，SHA-256：`a8626b9447fe0eef4370c2a3d47760b8f162e67dc09659e16d4abae90c35ced8`）
  * **GravityRAT（SpaceCobra）macOS 伪装聊天木马**：伪装安全加密聊天软件 `Enigma`（归档 `GravityRAT.zip` 共 3 个成员，体积 `17,006,974` 字节，SHA-256：`238458ac297a29807c39d94e4dc2536e57269726e71f664b2d62c44344466a18`），包含可执行体 `GravityRAT/Enigma/Enigma`（`17.0 MB`）与 PyInstaller 反编译 Python 2.7 源码 `Enigma.py`（`94,535` 字节，SHA-256：`6b2ff7ae79caf306c381a55409c6b969c04b20c8fda25e6d590e0dadfcf452de`）；C2 与日志回传端点：`hxxps://download[.]enigma[.]net[.]in/90954349[.]php`、`hxxps://download[.]enigma[.]net[.]in/share/`；定制 User-Agent：`M_22CE2F63F5FF02F6B9754242E4BEE237`
  * **关联模块化苹果生态间谍组件（Modular-Apple-Spyware）**：`SMSDelete.framework`（iOS `arm64` 动态框架，ZIP 封装 `80,203` 字节，共 30 个成员，SHA-256：`03ce636fa5e4be6e952216ff89c5f6e76fc4616dbc78b772d2c4e4a91bdf4036`，`Info.plist` 声明 `CFBundleIdentifier=com.example.SMSDelete`、`CFBundleExecutable=SMSDelete`、`DTPlatformName=iphoneos`，Xcode 12.1 / iPhoneOS 14.3 编译，含 `_CodeSignature/CodeResources`、`Headers/SMSDelete.h` 与 CocoaLumberjack 头文件）；同批同结构配套模块包括 `WifiList.framework`（`a933b89e`，`95.6 KB`）与 `PushMessage.framework`（`a838217a`，`200.2 KB`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：社会工程投递与伪装载体构建

* **行为序列与强迫交互**：
  1. **FinSpy 商业监控路径**：以框架归档 `org.logind.ctp.archive` 形式定向投递至目标 macOS 终端，内部将主载荷命名为 `logind` 并捆绑 `logind.kext` 内核扩展与 `logind.plist`，在文件系统与进程命名层面仿冒系统原生登录守护进程 `logind`。
  2. **GravityRAT 区域 APT 路径**：SpaceCobra 组织针对目标人员“寻求安全私密沟通”的心理需求，将木马打包为名为 `Enigma` 的安全加密聊天客户端，利用 Tkinter 图形框架绘制完整的聊天交互界面与文件选择对话框（`tkFileDialog`），以“可用且私密的安全通讯工具”作为社会工程掩护诱饵。
  3. **Modular-Apple-Spyware 插件化路径**：面向已失陷的苹果生态设备，攻击者将功能拆分为独立封装的 `.framework` 动态框架（`SMSDelete.framework`、`WifiList.framework`、`PushMessage.framework`），按监控任务需要模块化下发与加载。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体对话话术（`Enigma` 通过 Tkinter 构建聊天软件界面与品牌名称作为视觉掩护）。

#### 阶段 2：诱导安装、运行与系统级高危权限获取

* **行为序列与强迫交互**：
  1. **FinSpy 系统级提权与加载**：FinSpy 套件通过安装器或捆绑框架包释放 `storage.framework/Contents/MacOS/logind` 与 `logind.kext`，并结合同族记录中的 `AuthorizationExecuteWithPrivileges` 等管理员提权方式尝试加载内核扩展与注册系统级监控组件；主二进制符号表近乎完全剥离（`sym_count=1`），无任何前景 UI 窗口。
  2. **GravityRAT 全盘访问权限诱导**：受害者启动 `Enigma` 并进入 Tkinter 构建的聊天主界面后，木马在尝试访问受 macOS TCC 保护的用户目录或浏览器数据时触发操作受限错误，随即弹出 `tkMessageBox.showerror` 错误提示框，直接指导并催促用户前往「系统偏好设置 > 安全性与隐私」为 `Enigma` 授予「完全磁盘访问权限（Full Disk Access）」。
* **真实诱骗原话 / 界面文案**：

> **【GravityRAT `Enigma.py` 实测 `tkMessageBox.showerror` 授权诱导弹窗】**
> * `"Enigma: Operation Not Permitted."`（弹窗标题——Enigma：操作不被允许。）
> * `"Go to System Preferences > Security & Privacy and give Ful..."`（弹窗正文节选——前往系统偏好设置 > 安全性与隐私并授予完整……）

#### 阶段 3：隐蔽持久化驻留

* **行为序列与强迫交互**：
  1. **FinSpy 持久化**：归档内配套 `logind.plist` 及 `helper2`/`helper3` 等辅助组件，同族架构借助 `launchd` 与内核扩展 `logind.kext` 实现系统底层长期驻留（注：本地解包后的 `1cf36a2d` 顶层 Mach-O 符号表已剥离，具体调用链系同族机制记载）。
  2. **GravityRAT 定时任务持久化**：`Enigma.py` 通过 `os.system` 拼接并执行 `sudo crontab` 命令，向系统定时任务表写入每两分钟触发一次（`*/2 * * * *`）的持久化条目，确保木马进程在终端重启或被关闭后自动拉起。
  3. **Modular-Apple-Spyware 模块驻留**：借助带 `_CodeSignature/CodeResources` 目录结构的独立 iOS `arm64` 动态框架，作为失陷后持久化驻留的专项插件按需挂接运行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段新增界面文案。

#### 阶段 4：本地数据窃密、加密外传与痕迹清理

* **行为序列与强迫交互**：
  1. **GravityRAT 本地侦察与混合加密外传**：`Enigma.py` 调用 `os.popen('ls ~/Library/Safari')` 探测 Safari 浏览器配置目录，并导入 `sqlite3`、`subprocess`、`glob`、`hashlib` 等模块收集本地敏感数据与浏览器凭据；随后利用 `Elog` 类将异常与窃密日志构造为 `K=vErr`/`vLog` 表单并经 Base64 编码，借助 `requests` 会话（携带硬编码定制 `User-Agent: M_22CE2F63F5FF02F6B9754242E4BEE237`）结合 `AES` 与 `PKCS1_OAEP`（RSA）混合加密通道，回传至 `hxxps://download[.]enigma[.]net[.]in/90954349[.]php` 与 `/share/` 端点。
  2. **FinSpy 系统监控与模块化短信灭迹**：FinSpy 通过 `logind` 与 `logind.kext` 组件在后台执行系统级隐蔽监控；而在苹果生态模块化套件中，`SMSDelete.framework`、`WifiList.framework` 与 `PushMessage.framework` 分别对应短信告警清除灭迹、周边 Wi-Fi 列表采集及推送消息拦截（注：`03ce636f` 本地压缩包仅包含元数据与 `SMSDelete.h` 头文件层核验，主二进制字符串未展开）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段界面文案（全部窃密与外传均在后台静默完成）。

---

### 真实样本静态逆向与代码对抗特征

* **FinSpy 本地实样静态核验（`1cf36a2d8a2206cb4758dcdbd0274f21e6f437079ea39772e821a32a76271d46`）**：
  * **容器与载荷结构**：原归档 `FinSpy.zip` 内含 23 个成员，核心路径为 `FinSpy/org.logind.ctp.archive/storage.framework/Contents/MacOS/logind`；内层 Mach-O 文件魔数为 `cffaedfe`（64 位 `x86_64`），体积 `536,860` 字节，`ncmds=14`，`sym_count=1`（符号表高度剥离）。
  * **签名与明文特征**：`code_sig.signed=false`、`adhoc=false`，无签名证书与 Entitlements；因剥离与封装处理，顶层载荷未检出明文 URL、框架列表或行为字符串；捆绑同包内含 `logind.kext/Contents/MacOS/logind`（`20,392` 字节）、`logind.plist`、`7f.bundle`、`helper2`、`helper3`、`dataPkg` 及 `7FC.dat`/`AAC.dat`/`80C.dat`。
* **GravityRAT `Enigma.py` 反编译源码关键特征（`6b2ff7ae79caf306c381a55409c6b969c04b20c8fda25e6d590e0dadfcf452de`）**：
  * **反编译标识与 GUI 依赖**：文件首字节魔数为 `# uncomp`，系 `uncompyle6` 反编译的 Python 2.7 源码（`Embedded file name: Enigma.py`，`94,535` 字节）；导入完整 Tkinter GUI 与系统交互库：
    ```python
    import Tkinter as tk, ttk, tkFont as tkfont, tkFileDialog, tkMessageBox
    from Crypto.Cipher import AES, PKCS1_OAEP
    ```
  * **C2 配置、混合加密与持久化代码锚点**：
    * 回传端点：`dURL = 'hxxps://download[.]enigma[.]net[.]in/90954349[.]php'` 及 `hxxps://download[.]enigma[.]net[.]in/share/`
    * 会话指纹伪装：`SSN.headers.update({'User-Agent': 'M_22CE2F63F5FF02F6B9754242E4BEE237'})`
    * 权限诱导弹窗：`tkMessageBox.showerror('Enigma: Operation Not Permitted.', 'Go to System Preferences > Security & Privacy and give Ful...')`
    * 持久化与侦察命令：`os.system('sudo crontab -l ... */2 * * * * ...' | sudo crontab -)`、`os.popen('ls ~/Library/Safari')`；`Elog` 类通过 `K=vErr`/`vLog` 表单及 Base64 POST 上传日志。
* **Modular-Apple-Spyware `SMSDelete.framework` 静态特征（`03ce636fa5e4be6e952216ff89c5f6e76fc4616dbc78b772d2c4e4a91bdf4036`）**：
  * **容器与 `Info.plist` 元数据**：`80,203` 字节标准 ZIP（魔数 `504b0304`），内含 30 个成员，全部位于 `SMSDelete.framework/` 下；二进制 `Info.plist`（`bplist00`）声明 `CFBundleIdentifier=com.example.SMSDelete`、`CFBundleExecutable=SMSDelete`、`DTPlatformName=iphoneos`、`CFBundleSupportedPlatforms=iPhoneOS`、`arm64` 架构，编译环境为 Xcode 12.1 / iPhoneOS 14.3。
  * **代码签名与头文件**：包含 `SMSDelete.framework/_CodeSignature/CodeResources`、`Headers/SMSDelete.h` 及第三方日志库 `CocoaLumberjack` 头文件。

---

### 来源清单（权威网页 + 真实样本归档）

* **真实下载样本**：
  * **FinSpy macOS 伪装登录组件（`logind` 64-bit Mach-O）**：SHA-256：`1cf36a2d8a2206cb4758dcdbd0274f21e6f437079ea39772e821a32a76271d46` | 本地归档路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/FinSpy_1cf36a2d8a22_FinSpy.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/FinSpy_1cf36a2d8a2206cb.bin`
  * **GravityRAT `Enigma`（`Enigma.py` 反编译源码）**：SHA-256：`6b2ff7ae79caf306c381a55409c6b969c04b20c8fda25e6d590e0dadfcf452de` | 本地归档路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/GravityRAT_6b2ff7ae79ca_GravityRAT.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/GravityRAT_6b2ff7ae79caf306.py`
  * **Modular-Apple-Spyware `SMSDelete.framework`（iOS arm64 动态框架）**：[MalwareBazaar 样本归档](https://bazaar.abuse.ch/sample/03ce636fa5e4be6e952216ff89c5f6e76fc4616dbc78b772d2c4e4a91bdf4036/) | SHA-256：`03ce636fa5e4be6e952216ff89c5f6e76fc4616dbc78b772d2c4e4a91bdf4036` | 本地归档路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/iOS/malicious_samples/raw_archives/Modular-Apple-Spyware_03ce636fa5e4_03ce636fa5e4be6e952216ff89c5f6e76fc4616dbc78b772d2c4e4a91bdf4036.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/iOS/malicious_samples/payloads/Modular-Apple-Spyware_03ce636fa5e4be6e.zip`
