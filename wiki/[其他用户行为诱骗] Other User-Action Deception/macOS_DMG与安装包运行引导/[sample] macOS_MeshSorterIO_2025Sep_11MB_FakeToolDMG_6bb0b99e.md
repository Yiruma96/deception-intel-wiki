# [sample] macOS_MeshSorterIO_2025Sep_11MB_FakeToolDMG_6bb0b99e（11.5MB 无公证 DMG 内嵌仿 Chrome 图文引导绕过 Gatekeeper 与 Wails 自绘载荷实样）

* **攻击类型**：高危权限诱导 · 未签名 DMG 挂载背景图文引导绕过 Gatekeeper 与应用层对话框诱骗
* **活跃时间与地区**：归档记录首次捕获日期 2025-09-06 · 面向 macOS 桌面用户的跨区域分发样本（DMG 体积 11,519,831 字节 / 约 11.52 MB；具体受影响地区、发案数与涉案金额未在原始样本档案中披露）
* **涉事软件与样本**：
  * 情报关联站点与家族：`meshsorterio[.]com`（MalwareBazaar 情报标签 `dmg, meshsorterio-com`；家族归类 `MeshSorterIO-DMG`）
  * 内嵌载荷伪装模板：DMG 实提背景图套用 Google Chrome 浏览器安装引导视觉模板（`The browser built by Google`）
  * 签名与二进制形态：无代码签名、无 Apple 公证、无证书及 Entitlements；DMG 内含 `x86_64` 与 `arm64` 架构 Mach-O（基于 Wails + WebKit 自绘桌面框架）
  * 样本哈希：主载荷 DMG SHA-256 `6bb0b99e9d179bcc47b860f3357529dd4647f91dea0d78bf892850a17a367fac`；原始加密归档 ZIP SHA-256 `5c5e09dcc4751489212eaf8ee5e5bb9c93a48f5e3696bc677b915e1e4c01c1db`
  * 本地样本归档路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/MeshSorterIO-DMG_6bb0b99e9d17_6bb0b99e9d179bcc47b860f3357529dd4647f91dea0d78bf892850a17a367fac.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/MeshSorterIO-DMG_6bb0b99e9d179bcc.dmg`；本地解包留存路径：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\6bb0b99e9d179bcc\6bb0b99e9d179bcc47b860f3357529dd4647f91dea0d78bf892850a17a367fac.dmg`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒专业站点引流与大体积 DMG 投递

* **行为序列与强迫交互**：
  1. 2025-09-06 捕获情报显示，分发渠道关联独立域名 `meshsorterio[.]com`，以专业 SaaS / 3D 网格工具名义包装落地页吸引目标用户下载安装包。
  2. 区别于早期不足 1 MB 的轻量级假镜像，攻击者刻意将 DMG 磁盘映像体量扩充至 11.52 MB（`11,519,831` 字节），以逼真的桌面软件体量规避仅靠小文件体积阈值进行的初筛。
* **真实诱骗原话 / 界面文案**：原文未披露落地网页阶段的完整引流正文（仅 MalwareBazaar 情报标签记录其关联域名 `meshsorterio-com`）。

#### 阶段 2：挂载定制图文背景诱导手动绕过 Gatekeeper

* **行为序列与强迫交互**：
  1. 受害者双击挂载该 DMG 后，Finder 挂载窗口直接加载容器内嵌的背景大图（`has_bg_image=true`）。从本样本实际提取的背景图 `6bb0b99e9d17_dmg_background.png` 可见，攻击者直接复用了高仿 Google Chrome 安装引导模板，借主流浏览器品牌信任度掩护实际未签名的可执行载荷。
  2. 背景图在中央应用图标左右两侧放置了带鼠标与菜单图标的「STEP 1 Right Click」「STEP 2 Click "Open"」分步视觉指令，诱导用户通过右键菜单手动放行未公证程序，或在系统提示阻止后进入「系统设置 → 隐私与安全性」点击「仍要打开（Open Anyway）」，主动拆解 Gatekeeper 拦截防线。
* **真实诱骗原话 / 界面文案**：

> **【本样本实提 DMG 背景图原话（SHA-256 前缀 `6bb0b99e9d17`）】**
> * 顶部品牌标题：`"The browser built by Google"`（由 Google 打造的浏览器）
> * 绕过 Gatekeeper 分步操作指引：`"STEP 1 Right Click"`（第 1 步：右键点击） → `"STEP 2 Click "Open""`（第 2 步：点击“打开”）
> * 底部仿浏览器特性宣传文案：`"Stay safe while you browse"`（浏览时保持安全）、`"See anything, search anything."`（所见即所搜）、`"Your tabs, sorted."`（标签页井井有条）、`"Create a theme that's uniquely yours."`（打造专属主题）、`"The fast way to do things online"`（畅享极速在线体验）
>
> **【系统原生 Gatekeeper 放行面板文案（同行为序列官方界面参照）】**
> * `'"Example App" was blocked to protect your Mac. Apple could not verify "Example App" is free of malware that may harm your Mac or compromise your privacy.'`（“Example App”已被阻止以保护您的 Mac。Apple 无法验证“Example App”不含可能损害您的 Mac 或危害您隐私的恶意软件。）— 操作按钮：`Open Anyway`（仍要打开）

![阶段 2 实景（本样本实提载荷内嵌引导界面 · SHA-256 前缀 6bb0b99e9d17）：DMG 挂载窗口展示仿 Google Chrome 背景图，以 STEP 1 Right Click 与 STEP 2 Click "Open" 图文诱导绕过系统拦截](../../assets/samples/macos/6bb0b99e9d17_dmg_background.png)

![阶段 2 实景（同行为序列系统界面参照 · Apple 隐私与安全性面板）：引导受害者在未公证应用被阻断后手动点击「仍要打开（Open Anyway）」放行执行](../../assets/samples/macos/ref_official_apple_privacy_security_pane.png)

#### 阶段 3：Wails 自绘桌面框交互与后续提权诱骗

* **行为序列与强迫交互**：
  1. 经人工放行启动后，内层未签名 Mach-O 依赖 `Wails`、`WebKit`、`AppKit` 与 `Cocoa` 渲染前端交互界面；静态符号证实 `arm64` 切片包含 `WailsAlert` 与 `MessageDialog`、`OpenFileDialog`、`SaveFileDialog` 方法，可调起原生风格弹窗与文件选择器。
  2. 在同家族假工具与 `MacSync` 类后续攻击序列中，应用启动后常借“许可证激活 / 试用期到期”模态框留存用户，或进一步伪装系统组件弹出管理员密码授权框骗取高权限（注：本样本静态解包 `plists` 与 `scripts` 为空，未在二进制明文中直接检出具体激活文案或密码框字符，以下为同序列参照）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术与系统授权弹窗参照（同行为序列参考，非本样本静态直出字节）】**
> * 假工具激活提示（同族参考）：以需要输入许可证密钥（License Activation）或提示试用到期需升级激活的模态框引导继续操作。
> * 伪装系统组件请求变更弹窗（同序列实景参照）：`"com.apple.audio.driver2 wants to make changes. Enter your password to allow this."`（com.apple.audio.driver2 想要进行更改。请输入密码以允许此操作。）

![阶段 3 实景（同行为序列系统授权弹窗参照 · Objective-See 披露的伪装系统组件授权框）：放行执行后同类样本进一步伪装系统服务名索要管理员密码](../../assets/samples/macos/ref_lab_objsee_coldroot_daemon_auth.png)

#### 阶段 4：WebKit 交互扩展与外传行为边界

* **行为序列与强迫交互**：
  1. 二进制链接 `WebKit`、`Security`、`UniformTypeIdentifiers` 与 `libobjc`，支持在桌面端内嵌加载远程页面并处理用户输入及本地文件选择。
  2. 本地静态提取未发现 `LaunchAgents` plist 自启配置或持久化脚本，字符串扫描仅见一条无意义拼接串 `hxxp://chunkednosniffCreatedIM`，实际 C2 回连端点、窃密路径及运行时行为需通过动态沙箱执行进一步观测确认。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **UDIF 容器与压缩流特征**：
  * 本地 DMG 实测 `11,519,831` 字节，SHA-256 为 `6bb0b99e9d179bcc47b860f3357529dd4647f91dea0d78bf892850a17a367fac`，文件头 `78 da` 对应 zlib 压缩流（块类型含 `0x1` / `0x2` / `0x80000005` / `0xffffffff`）。
  * DMG 可正常解包（解压卷大小依层统计约 `24,486,912` 至 `30,754,816` 字节），确认为包含背景图（`has_bg_image=true`）的安装向导式磁盘映像。
* **内层 Mach-O 符号与签名状态**：
  * 卷内含 `x86_64` 与 `arm64` 等 Mach-O 可执行体（共 2–3 个 Mach-O 对象），所有提取出的 Mach-O 均呈现 `code_sig.signed=false`，`signing_id`、`certs` 与 `entitlements` 全部为空。
  * `arm64` 切片检出 Objective-C 类 `WailsAlert` 及方法 `MessageDialog:::::::::::`、`OpenFileDialog:::::::::::`、`SaveFileDialog:::::::`；链接框架包括 `AppKit`、`Cocoa`、`WebKit`、`Security`、`UniformTypeIdentifiers` 与 `libobjc`。
* **静态边界诚实说明**：
  * 卷内 `plists` 与 `scripts` 均为空，未见明文 C2 域名（仅检出噪声串 `hxxp://chunkednosniffCreatedIM`）或 `LaunchAgent` 持久化配置；`meshsorterio[.]com` 源自 MalwareBazaar 外部情报标签，而实提 DMG 背景图内容为仿 Google Chrome 右键打开教程，二者呈现分发站点与通用打包模板分离的特征。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 原档案未附独立外部网页报告链接（本篇依据 MalwareBazaar 样本归档元数据与本地实样静态解包取证整理；关联事件参考 `[事件] MacSync窃密木马伪装常用桌面工具下发定制背景磁盘映像图文引导放行并骗取密码案`）。
* **真实下载样本**：
  * 来源池：`MalwareBazaar_MacLocal`（情报标签 `dmg, meshsorterio-com`，首次捕获 `2025-09-06`）
  * 完整 SHA-256（DMG 主载荷）：`6bb0b99e9d179bcc47b860f3357529dd4647f91dea0d78bf892850a17a367fac`
  * 原始加密归档 ZIP SHA-256：`5c5e09dcc4751489212eaf8ee5e5bb9c93a48f5e3696bc677b915e1e4c01c1db`
  * 本地 `样本总库_All_Samples` 路径：
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/MeshSorterIO-DMG_6bb0b99e9d17_6bb0b99e9d179bcc47b860f3357529dd4647f91dea0d78bf892850a17a367fac.zip`
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/MeshSorterIO-DMG_6bb0b99e9d179bcc.dmg`
  * 本地辅助留存路径：
    * [6bb0b99e9d179bcc47b860f3357529dd4647f91dea0d78bf892850a17a367fac.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/6bb0b99e9d179bcc/6bb0b99e9d179bcc47b860f3357529dd4647f91dea0d78bf892850a17a367fac.dmg)
    * [6bb0b99e9d179bcc47b860f3357529dd4647f91dea0d78bf892850a17a367fac.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/6bb0b99e9d179bcc47b860f3357529dd4647f91dea0d78bf892850a17a367fac.zip)
