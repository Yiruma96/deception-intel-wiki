# [sample] macOS_AMOS_PasswordInFilename_AppPassword123Zip_126bb2ee（文件名明示解压口令 123 规避网关查杀的 AMOS 加密压缩包实样）

* **攻击类型**：密码框诱导 · 文件名明示弱口令加密 ZIP 绕过静态扫描 + 假冒系统升级 `osascript` 密码框 + Finder 扩展名文件收集与钥匙串窃取
* **活跃时间与地区**：首次捕获日期 2023-10-01 · 地区未披露 · 外层加密压缩包体积 `506,471` 字节（506.5 KB）
* **涉事软件与样本**：外层投递归档 `App_Password_123.zip`（文件名明示口令 `123`），内层可执行入口 `AppleApp`；恶意家族 `AMOS` / `AMOS (AtomicStealer)`；签名状态：内层 Mach-O 完全未签名（`signed=false`，无证书）；样本 SHA-256：`126bb2ee20046a47fac475e871a673d3bd213c130a13c93fb8327af85a03a6dd`；关联归档 SHA-256：`cfaeaa314625e17263afa8fd24839149e8d5198fe707d71a4cb45f3cbcbce51a`；本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/AMOS_126bb2ee2004_126bb2ee20046a47fac475e871a673d3bd213c130a13c93fb8327af85a03a6dd.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/AMOS_126bb2ee20046a47.zip`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：文件名明示解压口令的加密压缩包投递

* **行为序列与强迫交互**：
  1. 攻击者分发名为 `App_Password_123.zip`（506,471 字节，ZIP 头通用位标志 `0x0009` 置位加密）的受密码保护归档文件。
  2. 借由在文件名中直接写明 `Password_123`，诱导受害者在本地手动输入弱密码 `123` 解密释放内嵌载荷，从而使不具备弱口令自动暴力解密能力的邮件安全网关与网页云端静态查杀系统完全失效。
* **真实诱骗原话 / 界面文案**：

> **【投递文件名口令引导标识】**
> * `"App_Password_123.zip"`（以文件名直接明示解压口令 `123`，诱导用户本地手动解密）

#### 阶段 2：释放未签名 DMG 镜像并诱导运行

* **行为序列与强迫交互**：
  1. 受害者输入口令解压后释放内嵌的 DMG 磁盘映像。
  2. 该镜像内置自定义安装盘背景图（`has_bg_image=true`），内部 `Info.plist` 将可执行程序命名为 `AppleApp`（含 `x86_64 + arm64` 双架构切片，且 `signed=false` 无任何代码签名），诱导受害者挂载并手动放行启动。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段背景图上的具体文字内容。

#### 阶段 3：`osascript` 假冒系统升级模态密码框索密

* **行为序列与强迫交互**：
  1. 恶意载荷运行后不提供常规应用界面，而是调用 `osascript -e` 执行 `display dialog`，借“Required System Upgrade（需要系统升级）”名义弹出原生系统级模态对话框。
  2. 输入框启用 `hidden answer` 实现密文回显，掩饰输入行为，并在用户输错口令或取消时重弹重试，直至套取真实登录口令。
* **真实诱骗原话 / 界面文案**：

> **【`osascript` 假冒系统升级密码框原话（解包脚本字节片段）】**
> * `"Required System Upgrade. Please enter passphrase for..."`（需要系统升级。请输入口令以……）
>
> **【同序列系统偏好设置弹窗界面参考文案】**
> * `"System Preferences wants to make changes. Type your password to allow this."`（系统偏好设置想要进行更改。输入您的密码以允许此操作。）

![阶段 3 实景（本机实拍 · 同序列真实界面参照）：灰色系统风格模态弹窗，橙色挂锁图标下提示 "System Preferences wants to make changes. Type your password to allow this."，下方提供密码输入框与 OK 按钮](../../../../assets/samples/macos/ref_lab_jamf_syspref_single_ok_pwd.png)

#### 阶段 4：Finder 全盘按扩展名搜刮、钥匙串窃密与假损坏退场

* **行为序列与强迫交互**：
  1. 内层 Mach-O 导入 `_popen` 与 `_tcc`，执行 shell 及第二段 `osascript` 脚本。
  2. 脚本驱动 `Finder` 遍历用户目录，筛选并复制 `txt`、`rtf`、`doc`、`docx`、`xlx`、`key`、`wallet`、`jpg`、`png`、`web3` 等扩展名文件到 `~/fg` 暂存目录。
  3. 同步收集 `/Library/Keychains/login.keychain-db` 系统钥匙串与 `Google/Chrome/` 浏览器凭据目录并打包外传（静态提取未暴露最终 C2 地址）。
  4. 同序列载荷在窃密收尾阶段主动弹出伪造的“应用已损坏、建议推出磁盘映像”警告弹窗，诱导用户主动卸载映像以掩盖后台窃密痕迹。
* **真实诱骗原话 / 界面文案**：

> **【同序列退场掩护假损坏警告弹窗参考文案】**
> * `"\"TinkaOTP\" is damaged and can't be opened. You should eject the disk image."`（「TinkaOTP」已损坏，无法打开。您应该推出磁盘映像。）
> * `"This item is on the disk image \"TinkaOTP.dmg\". Chrome downloaded this disk image today at 8:27 AM from www.virustotal.com."`（此项目位于磁盘映像「TinkaOTP.dmg」上。Chrome 今天上午 8:27 从 www.virustotal.com 下载了此磁盘映像。）

![阶段 4 实景（本机实拍 · 同序列退场掩护弹窗）：深色系统警告框，左侧为黄色感叹号三角图标，提示应用已损坏且建议推出磁盘映像，底部提供 "Eject Disk Image" 与 "Cancel" 按钮](../../../../assets/samples/macos/ref_lab_objsee_fake_damaged_alert.png)

---

### 真实样本静态逆向与代码对抗特征

* **加密 ZIP 容器字节特征**：实体体积 `506,471` 字节，头部 magic 为 `504b030414000900`（本地文件头签名 `50 4b 03 04`、版本 `0x0014`、通用位标志 `0x0009`，其中 bit 0 加密位置位）。
* **解包 DMG 与 Mach-O 元数据**：内部 `Info.plist` 指定 `executable="AppleApp"`，包含背景图（`has_bg_image=true`），支持 `x86_64 + arm64` 双架构；`signed=false`（无代码签名与证书），导入符号包含 `_popen` 与 `_tcc`。
* **核心 `osascript` 与高价值字符串**：

```applescript
osascript -e 'display dialog "Required System Upgrade. Please enter passphrase for...
```

* **静态字符串锚点**：`hidden answer`、`login.keychain-db`、`Google/Chrome/`、`~/fg`（配套 `Finder` 扩展名遍历列表：`txt`、`rtf`、`doc`、`docx`、`xlx`、`key`、`wallet`、`jpg`、`png`、`web3`）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇为基于本地实样静态逆向与情报归档的单包案例分析，未附外部网页报告链接）
* **真实下载样本**：
  * 样本来源池：MalwareBazaar
  * 完整 SHA-256：`126bb2ee20046a47fac475e871a673d3bd213c130a13c93fb8327af85a03a6dd`
  * 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/AMOS_126bb2ee2004_126bb2ee20046a47fac475e871a673d3bd213c130a13c93fb8327af85a03a6dd.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/AMOS_126bb2ee20046a47.zip`
