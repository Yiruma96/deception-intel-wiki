# [sample] macOS_AMOS_Odyssey_2025May_FileDMG_PairedBinary_15b17ef3（2025年5月 Odyssey/AMOS 无公证 File.dmg 镜像诱导与静态加密载荷实样）

* **攻击类型**：密码框诱导 · 泛化文件名 `File.dmg` 镜像伪装 + 背景图两步右键绕过 Gatekeeper + 静态擦除双架构载荷延迟索密
* **活跃时间与地区**：首次捕获日期 2025-05-12 · 地区未披露 · 外层 `File.dmg` 实测体积 `402,210` 字节，UDZO（zlib）解压后 `1,398,784` 字节，内含 3 个 Mach-O 切片（`x86_64` 与 `arm64` 双架构）
* **涉事软件与样本**：伪装应用名 `File`（`Info.plist` 中 `CFBundleExecutable = File`），外层容器 `File.dmg`；恶意家族 `Odyssey-AMOS` / `AMOS (AtomicStealer)`；签名状态：无嵌入式开发者证书与 Entitlements，内层 Ad-Hoc 签名 `signing_id` 为 `File-555549440243acaf445a3a6b86562a46fdcb1a4a`；样本 SHA-256：`15b17ef342a4f87309e096286e35409f3d1d19a745b0979b64e8a1c0d8e803d7`；归档 ZIP SHA-256：`14ff22a41023172bfe52ec479b6f0f53dc58bcdfedc021fbeb0c2a597a0632a1`；本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/Odyssey-AMOS_15b17ef342a4_15b17ef342a4f87309e096286e35409f3d1d19a745b0979b64e8a1c0d8e803d7.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/Odyssey-AMOS_15b17ef342a4f873.dmg`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：泛化文档/文件磁盘映像投递

* **行为序列与强迫交互**：
  1. 2025-05-12 捕获的外层投递容器 `File.dmg`（402,210 字节，采用 UDZO zlib 压缩封装），刻意选用极度泛化的文件名 `File.dmg` 与入口可执行名 `File`（`CFBundleExecutable = File`），借常规文件传输伪装降低受害者戒心。
  2. 外部情报档案将该外层 `File.dmg` 归类为与同日（2025-05-12）捕获的 169 KB `Odyssey` 双架构 C++ 二进制载荷同波次配对投递样本（就本地 DMG 自身解包结果而言，内含 3 个 Mach-O 切片，外部投递网页未随镜像留存）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：DMG 背景图两步右键引导绕过 Gatekeeper

* **行为序列与强迫交互**：
  1. 受害者双击挂载 `File.dmg` 后，Finder 展示内置自定义背景图（`has_bg_image=true`）。
  2. 背景图左侧排列两张步骤卡片并用灰色弧形箭头指向右侧空应用图标占位框，明确指导用户执行“右键点击 -> 点击 Open（打开）”，手动绕过 macOS Gatekeeper 对无公证且仅具 Ad-Hoc 签名程序的首次运行阻断。
* **真实诱骗原话 / 界面文案**：

> **【DMG 挂载背景图引导文案】**
> * `"1 step Right click"`（第 1 步：右键点击）
> * `"2 step Click \"Open\""`（第 2 步：点击「打开」）

![阶段 2 实景（本机实拍 · 本样本实提 DMG 背景）：浅灰底色安装窗口背景，左侧列出 "1 step Right click" 与 "2 step Click \"Open\"" 两张卡片并附指针与手型图标，灰色弧形箭头指向右侧空应用图标槽位](../../../../assets/samples/macos/15b17ef342a4_dmg_background.png)

#### 阶段 3：延迟触发与假冒系统设置模态密码框索密（同家族行为）

* **行为序列与强迫交互**：
  1. 由于内层 Mach-O 对核心字符串表进行了加密/剥离，静态字节中仅暴露 `_system` 导入符号而不可见明文弹窗文本。
  2. 按 `Odyssey / AMOS` 家族同序列动态行为，载荷运行后在延迟窗口期经 `_system` 拉起 shell/脚本，在展示任何正常功能界面之前先行弹出高仿 `System Preferences` 模态密码框，借系统初始化或更改配置名义套取 macOS 开机口令。
* **真实诱骗原话 / 界面文案**：

> **【同序列假冒系统设置密码框参考文案（本样本静态串表加密不可见）】**
> * `"System Preferences wants to make changes. Type your password to allow this."`（系统偏好设置想要进行更改。输入您的密码以允许此操作。）

![阶段 3 实景（本机实拍 · 同序列真实界面参照）：灰色系统风格模态弹窗，橙色挂锁图标下提示 "System Preferences wants to make changes. Type your password to allow this."，下方设密码输入框与确认按钮](../../../../assets/samples/macos/ref_lab_jamf_syspref_single_ok_pwd.png)

#### 阶段 4：静默窃密与假「已损坏建议推出映像」尾窗退场掩护（同家族行为）

* **行为序列与强迫交互**：
  1. 载荷在运行期解密内存逻辑并完成钥匙串、浏览器凭据及加密钱包等数据收集与 C2 回传（静态字符串表未暴露具体 C2 域名或文件列表）。
  2. 窃密收割结束后，同序列载荷前台主动弹出伪造的“应用已损坏且无法打开、建议推出磁盘映像”系统警告框，诱导用户点击「Eject Disk Image」自行卸载镜像，掩盖后台静默窃密行为。
* **真实诱骗原话 / 界面文案**：

> **【同序列退场掩护假损坏警告弹窗参考文案】**
> * `"\"TinkaOTP\" is damaged and can't be opened. You should eject the disk image."`（「TinkaOTP」已损坏，无法打开。您应该推出磁盘映像。）
> * `"This item is on the disk image \"TinkaOTP.dmg\". Chrome downloaded this disk image today at 8:27 AM from www.virustotal.com."`（此项目位于磁盘映像「TinkaOTP.dmg」上。Chrome 今天上午 8:27 从 www.virustotal.com 下载了此磁盘映像。）

![阶段 4 实景（本机实拍 · 同序列退场掩护弹窗）：深色系统警告弹窗，左侧为黄色感叹号三角图标，称应用已损坏并建议推出磁盘映像，底部提供 "Eject Disk Image" 与 "Cancel" 按钮](../../../../assets/samples/macos/ref_lab_objsee_fake_damaged_alert.png)

---

### 真实样本静态逆向与代码对抗特征

* **DMG 容器元数据**：外层 `File.dmg` 实测 `402,210` 字节，头部 magic `78da`（UDZO zlib 压缩容器），解包后体积 `1,398,784` 字节，`has_bg_image = true`；`Info.plist` 中 `CFBundleExecutable` 为 `File`（包含标准 Apple DTD `http://www.apple.com/DTDs/PropertyList-1.0.dtd`）。
* **Mach-O 切片与签名**：内含 3 个 Mach-O 切片，覆盖 `x86_64` 与 `arm64` 双架构；无嵌入式证书、无 Entitlements，采用 Ad-Hoc 签名，CodeDirectory `signing_id` 为 `File-555549440243acaf445a3a6b86562a46fdcb1a4a`。
* **符号剥离与静态边界**：内层 3 份切片导入符号均极度精简，仅导入 `_system`，Objective-C 类表与方法表（`objc_classes` / `objc_methods`）均为空；`scripts`、`urls` 与 `certs` 在外层静态提取中为空，核心交互文本与 C2 地址经加密或动态加载保护。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇为基于本地实样静态逆向与情报归档的单包案例分析，未附外部网页报告链接）
* **真实下载样本**：
  * 样本来源池：MalwareBazaar
  * 完整 SHA-256：`15b17ef342a4f87309e096286e35409f3d1d19a745b0979b64e8a1c0d8e803d7`
  * 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/Odyssey-AMOS_15b17ef342a4_15b17ef342a4f87309e096286e35409f3d1d19a745b0979b64e8a1c0d8e803d7.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/Odyssey-AMOS_15b17ef342a4f873.dmg`
