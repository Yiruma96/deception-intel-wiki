# [sample] macOS_PureLand_LauncherDMG_11MB_CrackedSite_5031aa79（PureLand 假链游/破解启动器 Pure Land Launcher.dmg 窃密样本）

* **攻击类型**：macOS 密码框诱导（Credential Phishing）· 假冒链游/破解软件启动器 DMG 投毒与前置模态系统密码框窃密
* **活跃时间与地区**：首次捕获时间 `2023-03-20`（情报归档记录） · 面向全球 macOS 桌面端、游戏玩家及加密货币用户分发（原文未披露具体感染数量与涉案金额）
* **涉事软件与样本**：伪装交付文件 `Pure Land Launcher.dmg`（体积 `11,391,539` 字节，解压后 `11,929,088` 字节，内含 1 个 Mach-O 载荷）；恶意家族 `PureLand`（关联主事件：`[事件] Realst链游安装器伪造macOS系统密码框窃取钥匙串与加密钱包`）；情报记录分发域名 `mac-cracked23[.]site`，内含品牌字符串 `pureland[.]app`；情报记录 CodeSign ID `pureland-555549447663842f217036ba9db25cdc26f810c4`（Ad-Hoc 临时签名，无有效 Apple 开发者公证证书）；样本 SHA-256 `5031aa79912fb23bcbe2209e015974fccb4b9e9334a9e8801833f07bd3a5ccfc`（归档包 SHA-256 `00d7173ce5ab043d6e89d62b3f05331cfdaa9aac6fec32db65882223921d3041`）；本地样本总库路径 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/PureLand_5031aa79912f_5031aa79912fb23bcbe2209e015974fccb4b9e9334a9e8801833f07bd3a5ccfc.zip` 与 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/PureLand_5031aa79912fb23b.dmg`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（盗版/破解站点分发假启动器）

* **行为序列与强迫交互**：
  1. 攻击者通过盗版与破解软件分发域 `mac-cracked23[.]site` 投放伪装为游戏/链游启动器的 `Pure Land Launcher.dmg`（`11.39 MB`）。
  2. 受害者下载该体积逼真的磁盘镜像文件，误以为获取了正版或破解游戏启动器。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：诱导挂载与绕过系统拦截

* **行为序列与强迫交互**：
  1. 受害者双击打开 `Pure Land Launcher.dmg` 挂载镜像（容器解析无诱导背景图）。
  2. 由于载荷缺乏有效的 Apple 开发者公证签名（情报记录为 Ad-Hoc 临时签名 `pureland-55554944*`），系统 Gatekeeper 会触发未验证开发者提示；受害者按常规侧载习惯通过右键“打开”或系统设置“仍要打开”放行执行内层载荷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：前置模态密码框强迫交互与口令窃取

* **行为序列与强迫交互**：
  1. 依据 PureLand 家族动态行为序列，应用启动后不展示任何真实游戏启动器主界面，而是直接通过 `osascript`（`display dialog ... with hidden answer`）拉起置顶、居中的系统原生风格模态密码框。
  2. 弹窗以安装初始化或安全组件校验为名义索取用户开机登录密码，隐藏「跳过/稍后」等弱化退路，迫使用户在密码框输入明文口令并点击 `OK`。
* **真实诱骗原话 / 界面文案**：

> **【同序列参照界面文案 · 假系统授权弹窗】**
> * `"System Preferences wants to make changes. Type your password to allow this."`（“系统偏好设置想要进行更改。输入您的密码以允许此操作。”）

![阶段 3 实景（同序列参照）：启动首屏前置弹出 System Preferences 风格模态密码框](../../../../assets/samples/macos/ref_lab_jamf_syspref_single_ok_pwd.png)

#### 阶段 4：钥匙串及钱包窃密外传与假报错退场掩护

* **行为序列与强迫交互**：
  1. 依据 PureLand 家族情报链，获取用户密码并解锁权限后，载荷在后台访问 `~/Library`、浏览器配置及系统钥匙串（如调用 `security find-generic-password -ga 'Chrome'` 提取 Chrome 主密钥），将浏览器 Cookie、自动填充凭据、加密钱包及桌面敏感文件打包为归档经 HTTPS POST 外传。
  2. 窃密完成后，前台故意弹出「版本不兼容/缺少组件」错误提示页，假装软件因环境问题无法在当前 Mac 运行，诱导用户放弃排查并消除其怀疑。
* **真实诱骗原话 / 界面文案**：

> **【同序列参照界面文案 · 退场掩护兼容性报错页】**
> * `"Please click the ▶️ button on the top bar to continue."`（“请点击顶部栏的 ▶️ 按钮以继续。”）
> * `"The file couldn't be opened due to a compatibility issue. This usually happens when required components or extensions are missing. Launching the \"Compatibility Wizard\" with ▶️ (or ⌘+R) will resolve the issue. It will automatically install the latest components and required extensions."`（“由于兼容性问题，无法打开该文件。这通常在缺少必需组件或扩展时发生。使用 ▶️（或 ⌘+R）启动‘兼容性向导’将解决此问题，它会自动安装最新组件和所需扩展。”）

![阶段 4 实景（同序列参照）：后台窃密完成后弹出假兼容性错误提示页作为退场掩护](../../../../assets/samples/macos/ref_lab_darktrace_fake_compat_error.png)

---

### 真实样本静态逆向与代码对抗特征

* **磁盘容器与二进制结构**：本地 `Pure Land Launcher.dmg` 实测体积 `11,391,539` 字节，文件魔数为 `78017375f3540870`；DMG 容器解析成功，解压后体积 `11,929,088` 字节，无背景图（`has_bg_image=false`），内含 `1` 个 Mach-O 载荷。
* **静态提取字符串与证据边界**：本地静态提取命中 Apple PropertyList DTD 声明（`hxxp://www[.]apple[.]com/DTDs/PropertyList-1[.]0[.]dtd`）及 `#pureland[.]app`、`pureland[.]app` 品牌标识串；本地解包静态切片中未直接提取出 `Info.plist`、独立脚本、证书链以及 `mac-cracked23[.]site` 或 `find-generic-password` 明文，上述分发域名、Ad-Hoc 签名 ID 及模态弹窗/钥匙串提取链路源自 MalwareBazaar 情报记录与 PureLand 家族关联行为特征。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无外部网页报告（本篇基于 MalwareBazaar_MacLocal 单包实样逆向与档案归档整理）
* **真实下载样本**：
  * 来源池：`MalwareBazaar_MacLocal` · 样本 SHA-256：`5031aa79912fb23bcbe2209e015974fccb4b9e9334a9e8801833f07bd3a5ccfc`（归档 SHA-256：`00d7173ce5ab043d6e89d62b3f05331cfdaa9aac6fec32db65882223921d3041`）
  * 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/PureLand_5031aa79912f_5031aa79912fb23bcbe2209e015974fccb4b9e9334a9e8801833f07bd3a5ccfc.zip`；`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/PureLand_5031aa79912fb23b.dmg`
