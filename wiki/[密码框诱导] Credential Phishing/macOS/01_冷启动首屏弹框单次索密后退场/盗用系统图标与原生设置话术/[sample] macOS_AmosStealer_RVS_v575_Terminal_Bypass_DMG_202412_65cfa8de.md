# [sample] macOS AmosStealer RVS_v.5.75.dmg 同模板拖入 Terminal.app 绕过 Gatekeeper 实样

* **攻击类型**：凭据钓鱼（密码框诱导）· 批量生成模板 DMG 镜像引导「拖入终端执行」绕过 Gatekeeper 并触发前置模态假密码框与假损坏退场弹窗
* **活跃时间与地区**：2024-12-21 首次捕获（MalwareBazaar 归档样本，早于 `PollensSetup_v.5.41.dmg` 约 5 周，共享同一批量生成模板，同期同命名范式包括 `Launcher_v.7.38.dmg`、`KakaoTalk_v.7.40.dmg` 等）；未披露具体国家/地区与感染人数。
* **涉事软件与样本**：
  * 恶意家族：`AmosStealer` / `AMOS (AtomicStealer)`
  * 伪装安装包与内部构件：`RVS_v.5.75.dmg`（压缩体积 `454,598` 字节 / 约 443 KB；zlib HFS+ 块解压体积 `1,763,328` 字节 / 约 1.68 MiB）；卷内含 3 个 Mach-O（`x86_64` + `arm64` 双架构）、分段 Base64 `bash` + `osascript` 启动脚本，以及 `Terminal.app`、`com.apple.Terminal`、`.1.dylib`、`libSystem.B.dylib`、Info.plist DTD 引用
  * 签名与权限声明：ad-hoc 自签名（`signing_id`: `target-5555494444586546f7fb37469d3eaee67bb44bbe`），权限声明 `["com.apple.application-identifier"]`，无有效 Apple 商业证书
  * 样本 SHA-256：`65cfa8debb157a91e0110fb7579f466e405d5b8aa9d53ff9339632bf4494b1cc`（关联归档记录引用哈希 `79f30d848bbb129cb39c86e24d466ba9b8d0a346e5c3815e91e85efc6295768a`）
  * 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/AmosStealer_65cfa8debb15_65cfa8debb157a91e0110fb7579f466e405d5b8aa9d53ff9339632bf4494b1cc.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/AmosStealer_65cfa8debb157a91.dmg`（归档留存路径：`corpus/samples/unpacked/65cfa8debb157a91/RVS_v.5.75.dmg`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：自动化模板伪装镜像投递与终端拖放诱导

* **行为序列与强迫交互**：
  1. 攻击者使用 `<Brand>_v.<X>.<YY>.dmg` 自动化生成器批量生成 `RVS_v.5.75.dmg`（443 KB），借软件名称与小版本号冒充正版更新包诱导下载。
  2. 受害者挂载镜像后，内部高分辨率白底背景图引导用户打开 Terminal 并把待安装程序拖入终端执行，从而绕过 Finder 双击触发的 Gatekeeper 拦截弹窗。
* **真实诱骗原话 / 界面文案**：

> **【本样本实提 DMG 安装背景图文案】**
> * `"[ SETUP ]"`（【安装】）
> * `"OPEN TERMINAL, DRAG AND DROP TO INSTALL THE APP"`（打开终端，拖放以安装该应用）

![阶段 1 实景（本样本实提载荷图）：RVS_v.5.75.dmg 白底安装背景图，展示 [ SETUP ] 与 OPEN TERMINAL, DRAG AND DROP TO INSTALL THE APP 引导语及向右拖放箭头](../../../../assets/samples/macos/65cfa8debb15_dmg_background.png)

#### 阶段 2：Base64 分段脚本解码与目标挂载卷筛选

* **行为序列与强迫交互**：
  1. 在 Terminal 上下文执行卷内 `bash` 脚本，调用 `bash -c "$(echo "$funcname" | base64 -D)"` 对内嵌 Base64 字符串解码。
  2. 解码前段调用 `osascript -e` 遍历 `list disks` 挂载列表，筛选卷名包含 `"RVS"` 的当前镜像并拉起内层双架构 Mach-O 载荷（导出 `_system` 执行 shell 链）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：前置模态假系统密码框索密与后台窃密

* **行为序列与强迫交互**：
  1. 参照同家族行为序列，载荷在未展现正常软件界面之前先行弹出 `System Preferences` 风格模态密码框套取系统登录密码。
  2. 获取凭据后在后台采集系统钥匙串、浏览器凭据及加密钱包文件并外传（注：静态提取到的脚本片段止于卷名 `"RVS"` 判断处，后段弹窗话术与 C2 地址未见于静态明文，系同家族序列行为关联）。
* **真实诱骗原话 / 界面文案**：

> **【同家族前置模态索密弹窗参照文案】**
> * `"System Preferences wants to make changes. Type your password to allow this."`（系统偏好设置想要进行更改。键入您的密码以允许此操作。）
> * `"Required App Helper. Please enter..."`（需要应用辅助程序。请输入……）

![阶段 3 实景（同序列真实界面参照）：启动后首屏即弹出的 System Preferences wants to make changes. Type your password to allow this. 前置模态密码框，借系统设置名义索取开机口令](../../../../assets/samples/macos/ref_lab_jamf_syspref_single_ok_pwd.png)

#### 阶段 4：伪造「应用已损坏建议推出映像」尾窗退场掩护

* **行为序列与强迫交互**：
  1. 窃密完成后，参照同序列退场掩护机制弹出伪造系统损坏警告窗，诱导用户点击「推出磁盘映像（Eject Disk Image）」自行卸载镜像，借安装包损坏假象掩盖后台已完成窃密的事实。
* **真实诱骗原话 / 界面文案**：

> **【同家族退场掩护假崩溃弹窗参照文案】**
> * `'"TinkaOTP" is damaged and can\'t be opened. You should eject the disk image.'`（“TinkaOTP”已损坏，无法打开。您应该推出该磁盘映像。）

![阶段 4 实景（同序列真实界面参照）：窃密完成后弹出的伪造系统损坏告警窗口，诱导用户点击 Eject Disk Image 自行卸载镜像以掩盖窃密事实](../../../../assets/samples/macos/ref_lab_objsee_fake_damaged_alert.png)

---

### 真实样本静态逆向与代码对抗特征

* **DMG 模板结构与分阶段 Shell**：`RVS_v.5.75.dmg` 实测 `454,598` 字节，文件头魔数 `78da` 证实为 zlib 压缩 HFS 镜像，解压总体积 `1,763,328` 字节（约 1.68 MiB），相比 125 KB 变种增大主要源自高分辨率诱导背景图。提取脚本采用 `bash -c "$(echo "$funcname" | base64 -D)"` 执行分阶段解码，内嵌 Base64 前缀 `IyEvYmluL2Jhc2gK...` 解码为：
  ```applescript
  #!/bin/bash
  osascript -e 'on run ... set volumeList to list disks ... if vol contains "RVS"
  ```
* **内层 Mach-O 符号与签名特征**：卷内释放 3 个 Mach-O 切片（`x86_64` + `arm64` 双架构），导出符号仅见 `_system`（`sym_count = 14`），无 ObjC 类/方法及明文 URL；采用 ad-hoc 签名（`signing_id = "target-5555494444586546f7fb37469d3eaee67bb44bbe"`，`entitlements = ["com.apple.application-identifier"]`，无有效证书），另含 Info.plist DTD 引用（`hxxp://www[.]apple[.]com/DTDs/PropertyList-1[.]0[.]dtd`）。
* **静态边界说明**：DMG 实提背景图、Base64 卷名筛选前缀、`Terminal.app` 引用、`_system` 符号与 ad-hoc 签名均经本样本字节级核验；被截断后的后段 `osascript` 假密码框完整话术及 C2 地址在静态样本中不可见，依据 AMOS 同家族序列补全。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇为 MalwareBazaar 归档单包实样逆向分析档案；关联父级事件参考：`[事件] JaskaGO跨平台Go窃密木马伪装Mac常用软件附带绕过Gatekeeper操作指引并调sudo窃取钥匙串与钱包案`）。
* **真实下载样本**：
  * [MalwareBazaar 样本页面（SHA-256: 65cfa8debb157a91e0110fb7579f466e405d5b8aa9d53ff9339632bf4494b1cc）](https://bazaar.abuse.ch/sample/65cfa8debb157a91e0110fb7579f466e405d5b8aa9d53ff9339632bf4494b1cc/)
  * 完整 SHA-256：`65cfa8debb157a91e0110fb7579f466e405d5b8aa9d53ff9339632bf4494b1cc`
  * 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/AmosStealer_65cfa8debb15_65cfa8debb157a91e0110fb7579f466e405d5b8aa9d53ff9339632bf4494b1cc.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/AmosStealer_65cfa8debb157a91.dmg`
