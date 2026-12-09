# [sample] OSX_Keydnap_TrailingSpace_5bbb78bc（文稿扩展名伪装诱双击并借提权弹窗转储钥匙串）

* **攻击类型**：高危权限诱导 · 文档扩展名/尾随空格伪装诱骗双击执行、系统授权弹窗诱骗提权、LaunchAgent 保活持久化与钥匙串凭据窃密
* **活跃时间与地区**：历史在野样本（Objective-See 样本库收录）· 面向全球 macOS 用户 · 具体发案数、感染量与涉案金额未披露
* **涉事软件与样本**：
  * **伪装载体**：命名为 `License.rtf`（同家族经典手法采用末尾隐藏空格 `License.rtf ` 以绕过 RTF 文稿默认打开关联并直启终端执行）的 64 位 Mach-O 可执行文件；同压缩包并列 `Keydnap/Transmission_2.92.dmg`（8,214,575 字节，魔数 `425a6831`）
  * **恶意家族**：`OSX.Keydnap`
  * **签名信息**：部分记录标注 Ad-Hoc 临时签名 `Loader-55554944e782fd4c1851397890d508d52bfefcd1`（无正规开发者证书与 Entitlements）
  * **持久化与窃密目标**：`Library/LaunchAgents/com.geticloud.icloud.photo.plist`、`%s/Library/Keychains/login.keychain`
  * **外联 IP 探测端点**：`hxxps://api[.]ipify[.]org`、`hxxp://icanhazip[.]com`、`hxxp://www[.]trackip[.]net/ip`
  * **核心载荷哈希**：`5bbb78bc80830c60388c494d961bbe7036d90d8c161120c7aa7ccb2d8e9cc361`（归档内路径 `Keydnap/License.rtf`，3,097,280 字节，`x86_64` Mach-O）
  * **归档包哈希**：`89034be5bd4c1981eb7f11db1035dd20e5b9da659b8f353c7e4ff6258db3ff8b`（`Keydnap.zip`，9,304,382 字节，含 `3` 项）
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/OSX.Keydnap_5bbb78bc8083_Keydnap.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/OSX.Keydnap_5bbb78bc80830c60.rtf`（解包实样：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\5bbb78bc80830c60\inner_extracted\5bbb78bc_License.rtf`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（许可文档与客户端镜像同包投递）

* **行为序列与强迫交互**：
  1. 攻击者通过软件下载渠道或压缩归档（`Keydnap.zip`）投递载荷，包内将恶意程序命名为 `License.rtf`（与 `Transmission_2.92.dmg` 同包并列），利用用户查看“软件许可协议文档”的习惯降低防备。
  2. 用户解压归档后，在访达（Finder）中看到呈现许可文稿外观的 `License.rtf` 文件，准备双击打开阅读。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段施害方独立文字话术。

![阶段 1 实景（序列实拍参照）：面向开发与工具用户的授权命令引导与系统口令提示参照场景（展示攻击链常见的引导步骤与原生鉴权窗组合）](../../../../assets/samples/macos/ref_lab_jamf_dev_terminal_installer.png)

#### 阶段 2：扩展名欺骗绕过文稿关联直接执行

* **行为序列与强迫交互**：
  1. 按 `OSX.Keydnap` 家族经典规避手法，恶意可执行体在 `.rtf` 扩展名末尾附加隐藏空格（`License.rtf `），使得 macOS LaunchServices 无法将其匹配给文本编辑器打开，而将其视作无关联的 Mach-O 可执行文件。（注：本地静态解包记录显示成员名为 `Keydnap/License.rtf`，该文件实际为 3,097,280 字节 `x86_64` Mach-O）。
  2. 用户双击该“许可文档”后，系统直接拉起 Terminal 终端或直接执行 Mach-O 本体，使用户误以为文档正在加载。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：触发系统管理员授权弹窗诱骗输入口令

* **行为序列与强迫交互**：
  1. 载荷执行后链接 `Security.framework` 并调用 `_AuthorizationCreate` 与 `_AuthorizationExecuteWithPrivileges` 接口，弹出 macOS 原生系统级管理员授权对话框（非自绘假弹窗，口令由系统校验）。
  2. 用户误以为“打开/验证当前许可文档或配套软件”需要管理员授权而输入设备密码，恶意进程随即获得 root 级特权执行通道；在相关高危权限扩权序列中，攻击链还可能进一步引导至「Security & Privacy → Accessibility」授予电脑控制权限。
* **真实诱骗原话 / 界面文案**：

> **【系统原生授权框（同家族诱发参考文案）】**
> * `"… wants to make changes."`（……想要进行更改。）
>
> **【原文转述话术】**
> * 诱导用户误以为打开 `License.rtf` 许可文档或完成环境初始化需要系统管理员权限，从而在原生授权对话框中输入密码。

![阶段 3 实景（序列实拍参照）：macOS 系统授权弹窗参照（锁图标旁提示服务请求更改并要求输入密码以允许操作）](../../../../assets/samples/macos/ref_lab_objsee_coldroot_daemon_auth.png)

![阶段 3 实景（序列实拍参照）：macOS「Security & Privacy → Privacy → Accessibility」辅助功能权限面板参照](../../../../assets/samples/macos/ref_lab_objsee_coldroot_tcc_accessibility.png)

#### 阶段 4：持久化保活、钥匙串转储与外传

* **行为序列与强迫交互**：
  1. **开机自启与保活**：借助 `_AuthorizationExecuteWithPrivileges` 获取的提权上下文，将仿冒 iCloud 命名的配置文件写入 `Library/LaunchAgents/com.geticloud.icloud.photo.plist`（二进制内含静态解密出的 plist 片段 `RunAtLoad=true` 与 `KeepAlive`），并通过 `launchctl load %s` 立即装载实现开机自启与进程防撤保活。
  2. **钥匙串凭据窃取**：直接瞄准 `%s/Library/Keychains/login.keychain`（含 `"Passwords not saved"` 处理分支），枚举并转储系统及应用保存在登录钥匙串中的明文口令与凭据。
  3. **主机指纹采集与公网外联**：调用 `sysctl` / `sysctlbyname` 采集主机硬件与系统信息，通过 `libcurl` 访问 `hxxps://api[.]ipify[.]org`、`hxxp://icanhazip[.]com` 与 `hxxp://www[.]trackip[.]net/ip` 获取受害者出口公网 IP，并配合内嵌的 `base64` 编码二阶段载荷将窃取数据回传至 C2 服务器（C2 地址于运行时下发）。

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 二进制画像与签名状态**：
  * 本地实测 `Keydnap/License.rtf` 大小为 `3,097,280` 字节，文件魔数为 `0xcffaedfe`（64 位 `x86_64` 架构，包含 `93` 个符号）。
  * 元数据记录其为 Ad-Hoc 临时签名（`adhoc=true`、`signing_id="Loader-55554944e782fd4c1851397890d508d52bfefcd1"`），无真实开发者证书与 Entitlements（`certs=[]`、`entitlements=[]`）。
* **核心提权与系统库导入符号**：
  * 静态链接 `/System/Library/Frameworks/Security.framework/Versions/A/Security` 与 `IOKit`。
  * 导入 `_AuthorizationCreate` 与 `_AuthorizationExecuteWithPrivileges` 符号，直接证实其通过系统原生 Authorization Services 弹窗请求管理员提权并执行特权指令的链路。
* **钥匙串目标、持久化配置与嵌入式载荷明文锚点**：
  * 持久化相关明文串：`"launchctl load %s"`、`"%s/Library/LaunchAgents/%s.plist"`、`Library/LaunchAgents/com[.]geticloud[.]icloud[.]photo[.]plist`，以及静态解密的 plist 配置字段 `RunAtLoad=true`、`KeepAlive`。
  * 钥匙串窃取明文串：`"%s/Library/Keychains/login[.]keychain"` 及 `"Passwords not saved"`。
  * 外联端点与二阶段载荷：二进制明文包含 `hxxps://api[.]ipify[.]org`、`hxxp://icanhazip[.]com`、`hxxp://www[.]trackip[.]net/ip` 三个公网 IP 探测地址，以及一段长 `base64` 编码载荷。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立新增外部网页报告（本篇基于本地 Objective-See 样本库实样静态逆向与既有家族行为档案重构）。
* **真实下载样本**：
  * 核心载荷 SHA-256：`5bbb78bc80830c60388c494d961bbe7036d90d8c161120c7aa7ccb2d8e9cc361`（`Keydnap/License.rtf`）
  * 归档包 SHA-256：`89034be5bd4c1981eb7f11db1035dd20e5b9da659b8f353c7e4ff6258db3ff8b`（`Keydnap.zip`）
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/OSX.Keydnap_5bbb78bc8083_Keydnap.zip`；`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/OSX.Keydnap_5bbb78bc80830c60.rtf`
  * 本地解包实样路径：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\5bbb78bc80830c60\inner_extracted\5bbb78bc_License.rtf`
