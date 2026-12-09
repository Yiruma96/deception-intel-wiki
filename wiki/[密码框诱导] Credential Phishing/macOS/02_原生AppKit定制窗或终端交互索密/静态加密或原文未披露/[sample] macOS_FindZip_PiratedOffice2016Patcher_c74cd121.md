# [sample] OSX.FindZip/Patcher 盗版 Office 2016 Patcher.app 诱导激活与文件锁定样本分析（SHA-256: c74cd121）

* **攻击类型**：凭据钓鱼与密码框诱导 / 勒索软件（macOS 盗版 Office 2016 激活器诱导 + 伪造激活交互与管理员授权 + 本地文档加密压缩锁定）
* **活跃时间与地区**：Objective-See 历史归档样本（原始样本归档未披露具体首发年份、受害地区分布、发案数或涉案金额）
* **涉事软件与样本**：
  * 伪装应用与归档内路径：`Office 2016 Patcher.app`（归档 `FileCoder (FindZip, Patcher).zip`，内含 `FileCoder (FindZip, Patcher)/Office 2016 Patcher.app/Contents/Frameworks/libswiftCore.dylib`）
  * 应用占位 Bundle ID：`NULL.prova`（来自 `Office 2016 Patcher.app` 案卷记录）
  * 恶意家族：`OSX.FindZip-Patcher`（`FileCoder` / `FindZip` / `Patcher`）
  * 本地落盘校验实体与签名状态：`libswiftCore.dylib`（`Mach-O x86_64`，`5,297,152` 字节 / 5.3 MB；Ad-Hoc 临时签名 `signed=true`、`adhoc=true`、`signing_id=com.apple.dt.runtime.swiftCore`、`certs=[]`、`entitlements=[]`）
  * 关联外部连接：本地落盘 `libswiftCore.dylib` 静态提取 `urls=[]`，无外传密钥地址记录
  * 落盘实体 SHA-256（`libswiftCore.dylib`）：`c74cd121724b3bf1baa16d03e05f2891a8510a6aafeaca7078c6160012d4c7ce`
  * 原始归档包 SHA-256：`cf7e5fbe918eb7a61f307f4dcdb6beb7104c395716a6375706e3092d7c4a64a4`
  * 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/OSX.FindZip-Patcher_c74cd121724b_FileCoder (FindZip, Patcher).zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/OSX.FindZip-Patcher_c74cd121724b3bf1.dylib`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（盗版办公软件激活器社工分发）

* **行为序列与强迫交互**：
  1. 攻击者将恶意软件打包为 `Office 2016 Patcher.app`，通过盗版 BT 站点等渠道面向寻求免费破解 Microsoft Office 的 macOS 办公用户分发。
* **真实诱骗原话 / 界面文案**：原文未披露 BT 下载页的具体宣传话术。

#### 阶段 2：诱导启动与绕过 Gatekeeper

* **行为序列与强迫交互**：
  1. 受害者下载解压 `FileCoder (FindZip, Patcher).zip` 后获得 `Office 2016 Patcher.app`（占用位标识 `NULL.prova` 且附带 Swift 运行时库 `libswiftCore.dylib`）。
  2. 由于应用缺失有效 Apple Developer ID 公证证书，依赖盗版工具使用场景下用户习惯性通过右键“打开”绕过 Gatekeeper 拦截。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：端内强迫交互与激活授权诱导

* **行为序列与强迫交互**：
  1. `Office 2016 Patcher.app` 运行后以 Office 激活补丁界面诱导办公用户点击 `"Start"`（开始）按钮执行所谓激活/修补操作。
  2. 在同类 macOS 诱骗密码框交互序列中，应用常在执行核心操作前弹出仿 `System Preferences` 风格的单按钮模态授权窗口，以补丁写入或组件初始化名义索取管理员密码，并伪造 `xattr` 或修补进度界面增强可信度。
* **真实诱骗原话 / 界面文案**：

> **【案卷披露应用按钮文案】**
> * `"Start"`（开始）
>
> **【同序列参照弹窗界面文案（非本包静态明文直出）】**
> * `"System Preferences wants to make changes. Type your password to allow this."`（系统偏好设置想要进行更改。输入您的密码以允许此操作。）

![阶段 3 实景（同序列真实权限/密码界面参照）：启动或安装前弹出仿 System Preferences 模态密码框，借系统修改授权名义套取开机密码（画面实景：灰色系统弹窗，橙色挂锁图标，提示 System Preferences wants to make changes. Type your password to allow this.，下方为密码输入框与 OK 按钮）](../../../../assets/samples/macos/ref_lab_jamf_syspref_single_ok_pwd.png)

#### 阶段 4：全盘文档加密压缩锁定与退场掩护

* **行为序列与强迫交互**：
  1. 根据 `OSX.FindZip/Patcher` 案卷记录，恶意载荷在受害者点击激活后，瞬间以加密压缩包锁定全盘个人文档与凭据备份。
  2. 由于加密压缩所使用的密钥未向远端外传（亦无外部解码通道），导致受害者的个人文件被永久锁定且无法恢复。
  3. 在同类诱导软件退场掩护序列中，恶意程序在后台完成操作后常主动弹出伪造的「应用已损坏建议推出磁盘映像」报错框，掩盖后台恶意动作。
* **真实诱骗原话 / 界面文案**：

> **【同序列退场掩护参照弹窗文案（非本包静态明文直出）】**
> * `"“TinkaOTP” is damaged and can’t be opened. You should eject the disk image."`（“TinkaOTP”已损坏且无法打开。您应该推出磁盘映像。）

![阶段 4 实景（同序列真实权限/密码界面参照）：操作完成后弹出伪造损坏警告框，掩盖后台已完成恶意动作的事实（画面实景：深色系统警告弹窗，黄色三角图标，文案称 TinkaOTP 已损坏且无法打开、建议推出磁盘映像，含 Eject Disk Image 与 Cancel 按钮）](../../../../assets/samples/macos/ref_lab_objsee_fake_damaged_alert.png)

---

### 真实样本静态逆向与代码对抗特征

* **本地落盘实体精准核验（`libswiftCore.dylib`）**：
  * 本地已解包落盘的 SHA-256 `c74cd121724b3bf1baa16d03e05f2891a8510a6aafeaca7078c6160012d4c7ce` 实体对应归档内 `FileCoder (FindZip, Patcher)/Office 2016 Patcher.app/Contents/Frameworks/libswiftCore.dylib`（`5,297,152` 字节，64 位 Mach-O `x86_64`，magic `cffaedfe`，`ncmds=18`，`sym_count=21703`）。
  * 代码签名实测：`signed=true`、`adhoc=true`、`signing_id=com.apple.dt.runtime.swiftCore`、`certs=[]`、`entitlements=[]`。
  * 链接框架与符号：`frameworks=[CoreFoundation, Foundation, libobjc.A]`、`objc_classes=[_SwiftNativeNSError]`，含 Swift 标准库系统版本判定符号 `__swift_stdlib_operatingSystemVersion`、`__TMnVSC30_SwiftNSOperatingSystemVersion` 与 `__TWVVSC30_SwiftNSOperatingSystemVersion`。
* **静态分析边界说明**：本地提取校验的单体二进制 `libswiftCore.dylib` 属于 `.app` 随附的 Swift 运行时框架库，该文件自身的 `bin_certs=[]`、`bin_beh=[]`、`high_value_strings=[]`、`urls=[]`；案卷所述的 `NULL.prova` Bundle ID、`"Start"` 激活界面、伪造 `xattr` 及加密 ZIP 锁定勒索逻辑位于原始归档 `FileCoder (FindZip, Patcher).zip` 内 `Office 2016 Patcher.app` 的主可执行体，未直接包含于此 `dylib` 框架实体中。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无外部独立网页报告链接（本篇为基于本地持久化实样与 Objective-See 归档元数据重构的样本档案）。
* **真实下载样本**：
  * 样本家族 / 平台：`OSX.FindZip-Patcher` / `macOS`（Objective-See 样本池）
  * 落盘实体 SHA-256（`libswiftCore.dylib`）：`c74cd121724b3bf1baa16d03e05f2891a8510a6aafeaca7078c6160012d4c7ce`
  * 原始归档 SHA-256（`FileCoder (FindZip, Patcher).zip`）：`cf7e5fbe918eb7a61f307f4dcdb6beb7104c395716a6375706e3092d7c4a64a4`
  * 本地样本总库路径：
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/OSX.FindZip-Patcher_c74cd121724b_FileCoder (FindZip, Patcher).zip`
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/OSX.FindZip-Patcher_c74cd121724b3bf1.dylib`
