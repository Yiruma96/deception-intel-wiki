# [sample] Odyssey_ATTActiveArmor_873bbc32（冒充 AT&T ActiveArmor 的 Mach-O Universal Fat 载荷：C++ 编译期模板 `crypt<37211>` 加密脚本直入 `_system()` 案）

* **攻击类型**：密码框诱导 / macOS 编译期加密脚本调用 osascript 假系统密码弹窗窃密
* **活跃时间与地区**：2026-12-03 首发记录（本地归档实测样本；具体受害地区与感染总量未在样本档案中披露）
* **涉事软件与样本**：伪装载体 `ATTActiveArmor`（冒充美国运营商 AT&T 安全防护工具）；恶意家族 `Odyssey`（`OdysseyStealer`）；Mach-O Universal Fat 双架构二进制（`x86_64` + `arm64`，184,096 字节）；Ad-Hoc 签名 `ATTActiveArmor-55554944e65abbc8b09b4ec1a8920b036767a03d`（`flags=0x2`，无官方证书与 entitlements）；关键导出/模板符号 `__Z5cryptILm37211EEDaRAT__Kcj` 与导入符号 `_system`；SHA-256 `873bbc32d5cd9dadce18357451976d2b3aaeb06a6ce964aea88d4d9bf737c215`；本地样本总库路径 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/Odyssey_873bbc32d5cd_873bbc32d5cd9dadce18357451976d2b3aaeb06a6ce964aea88d4d9bf737c215.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/Odyssey_873bbc32d5cd9dad.macho`（已解包本地实样路径 `C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\873bbc32d5cd9dad\873bbc32d5cd9dadce18357451976d2b3aaeb06a6ce964aea88d4d9bf737c215.macho`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒 `AT&T ActiveArmor` 投递双架构载荷并诱导手动放行

* **行为序列与强迫交互**：
  1. 攻击者经仿冒 AT&T 的活动页或恶意广告投递名为 `ATTActiveArmor` 的 184,096 字节 Universal Fat 可执行文件（同时包含 `x86_64` 与 `arm64` 双架构切片）。
  2. 载荷仅携带 Ad-Hoc 签名 `ATTActiveArmor-55554944e65abbc8b09b4ec1a8920b036767a03d`，无苹果开发者证书、无公证且 `entitlements` 为空。
  3. 当遇到 Gatekeeper「未验证开发者」提示或在终端安装诱导场景下，攻击方借 `AT&T ActiveArmor` 品牌安全软件名义降低受害者警觉，引导通过「右键 -> 打开」或终端命令执行完成绕过。
* **真实诱骗原话 / 界面文案**：

> **【同序列参照终端安装引导与弹窗文案】**
> * 引导页面步骤文案参照：`"Installation via Terminal command: 1. Copy the installation command above. 2. Open the terminal on your device and paste the command, then press the 'Return' button. 3. Enter your device password and confirm the installation."`（参照页引导话术：指引用户复制安装命令到终端回车执行，并输入设备密码确认安装）
> * 弹窗提示参照：`"Installer wants to make changes. Enter your password to allow this."`（“安装程序想要进行更改，请输入您的密码以允许此操作”）

![阶段 1 实景（同行为序列终端/命令行安装诱导参照）：深色终端窗口执行 Base64 管道命令，上方叠加黄色警告三角的 Installer 密码弹窗，页面下方列出三步终端安装引导](../../../../assets/samples/macos/ref_lab_jamf_dev_terminal_installer.png)

#### 阶段 2：内存解密 37,211 字节脚本并经 `_system()` 拉起 `osascript` 假密码框

* **行为序列与强迫交互**：
  1. 该 Mach-O 不包含任何 ObjC 类/方法与图形 framework 链接，仅依赖 `dyld`、`libSystem.B` 与 `libc++.1`，导入表中唯一命令执行原语为 `_system`。
  2. 主函数 `main` 运行时调用未剥离的 C++ 编译期模板 `__Z5cryptILm37211EEDaRAT__Kcj`（反修饰为 `auto crypt<37211ul>(char const (&)[37211], unsigned int)`），将只读段内高熵密文（静态扫描仅见 `QCAQ:]+=@` 等加密短串）在内存中一次性解密还原为 37,211 字节的完整 AppleScript / Shell 载荷。
  3. 解密后的整段脚本直接传入 `_system()`，经 `/bin/sh` 拉起 `osascript`（`display dialog ... with hidden answer`），以「完成安全验证 / 延续安装」为借口弹出仿 macOS 系统密码框索取登录密码。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（同族动态行为参照）】**
> * 弹窗标题与图标做成 macOS 系统设置或安全验证样式，正文以「需要输入登录密码以完成安全验证/延续安装」为由索取开机密码，输入框隐藏字符，按钮为「好 / 取消」（OK / Cancel）；因整段脚本经 `crypt<37211>` 编译期加密，逐字原文无法从静态字符串表直出。

![阶段 2 实景（同行为序列真实权限弹窗参照）：灰色系统弹窗配橙色挂锁图标，提示“System Preferences wants to make changes. Type your password to allow this.”，下方为密码输入框与 OK 按钮](../../../../assets/samples/macos/ref_lab_jamf_syspref_single_ok_pwd.png)

#### 阶段 3：浏览器与钥匙串凭据窃密外传及假损坏尾窗退场

* **行为序列与强迫交互**：
  1. 取得受害者输入的系统登录密码后，解密后的脚本按 Odyssey 同族逻辑校验密码并批量收集浏览器凭据与钥匙串条目打包外传（静态二进制中无明文 URL 与高价值字符串，外传 C2 位于加密脚本内部）。
  2. 窃密完成后，同行为序列样本在前台主动弹出伪造的“应用已损坏建议推出磁盘映像”警告窗，诱骗用户自行推出镜像并掩盖失窃事实。
* **真实诱骗原话 / 界面文案**：

> **【同序列参照退场报错弹窗界面文案】**
> * `"“TinkaOTP” is damaged and can’t be opened. You should eject the disk image."`（参考警示框文案：“应用已损坏且无法打开，建议推出磁盘映像”，底部提供 `"Eject Disk Image"` 与 `"Cancel"` 按钮）

![阶段 3 实景（同行为序列真实退场报错弹窗参照）：深色系统警告弹窗配黄色感叹号三角图标，提示应用已损坏且无法打开、建议推出磁盘映像，含 Eject Disk Image 与 Cancel 按钮](../../../../assets/samples/macos/ref_lab_objsee_fake_damaged_alert.png)

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 双架构容器与极简导入面**：
  * 本地实样体积 `184,096` 字节，Magic 为 `cafebabe00000002`（Universal Fat 双架构 `x86_64` + `arm64`），`ncmds=17`、`sym_count=15`。
  * CodeDirectory 标识 `ATTActiveArmor-55554944e65abbc8b09b4ec1a8920b036767a03d`（`adhoc=true`、`certs=[]`、`entitlements=[]`）。
  * `LC_SYMTAB` 仅导入 `_system` 单一外部执行函数，`objc_classes=[]`、`objc_methods=[]`、`frameworks=[]`，属于典型的纯 C/C++ + POSIX shell 外壳调用架构。
* **编译期加密与静态取证边界**：
  * 符号分析捕获未剥离的 C++ 编译期加密模板符号 `__Z5cryptILm37211EEDaRAT__Kcj`（加密数组长度 `37,211` 字节），静态扫描全二进制仅检出 243 条加密乱码短串（如 `QCAQ:]+=@`），明文 URL 与高价值行为字符串全为空。
  * 静态边界说明：因采用 Universal Fat 封装与编译期整段加密，通用静态特征提取脚本在未针对性反混淆/解包切片时证书与行为串均显示为空；UI 假密码框逐字文案与外传 C2 均需运行期解密或动态执行方可直出，前述弹窗话术归为同族行为参考。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇为本地样本库单包逆向实证档案，关联专题：`[密码框诱导] Credential Phishing` / `Odyssey` 与 `MacSync` macOS 窃密器案）
* **真实下载样本**：
  * 核心载荷 SHA-256：`873bbc32d5cd9dadce18357451976d2b3aaeb06a6ce964aea88d4d9bf737c215`
  * 样本总库归档路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/Odyssey_873bbc32d5cd_873bbc32d5cd9dadce18357451976d2b3aaeb06a6ce964aea88d4d9bf737c215.zip`
  * 样本总库载荷路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/Odyssey_873bbc32d5cd9dad.macho`
  * 本地已解包实样路径：`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\873bbc32d5cd9dad\873bbc32d5cd9dadce18357451976d2b3aaeb06a6ce964aea88d4d9bf737c215.macho`
