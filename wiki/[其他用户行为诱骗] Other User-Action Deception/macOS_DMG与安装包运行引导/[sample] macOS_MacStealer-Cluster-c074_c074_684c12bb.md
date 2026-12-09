# [sample] macOS MacStealer-Cluster-c074（684c12bb）：DMG 内嵌图文引导右键绕过 Gatekeeper 与后续提权窃密链实样剖析

* **攻击类型**：高危权限诱导 · macOS Gatekeeper 侧载安装绕过与管理员授权诱导（`MacStealer-Cluster-c074`）
* **活跃时间与地区**：收录于 MalwareBazaar 在野恶意样本库（原始具体首发日期未披露）· 全球范围（macOS 桌面端）；单包 DMG 实样体积 `415,133` 字节，未披露感染规模或涉案金额统计。
* **涉事软件与样本**：
  * **恶意家族**：`MacStealer-Cluster-c074`
  * **伪装载体**：通用 `Installer` 安装器 / 伪装常用桌面应用或浏览器更新（如 FileZilla / 浏览器更新）DMG 磁盘映像（`684c12bbc9a4c11f6efa6ef8d9639f48a106c8dd3b7c6105e3f752f276cd6690.dmg`，`415,133` 字节）
  * **签名状态**：未签名 / 未公证侧载安装包
  * **高危交互与权限目标**：绕过 Gatekeeper 未公证侧载拦截、伪装系统组件索要管理员授权密码以写入持久化守护进程及获取 TCC 敏感权限
  * **实样 SHA-256**：`684c12bbc9a4c11f6efa6ef8d9639f48a106c8dd3b7c6105e3f752f276cd6690`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/MacStealer-Cluster-c074_684c12bbc9a4_684c12bbc9a4c11f6efa6ef8d9639f48a106c8dd3b7c6105e3f752f276cd6690.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/MacStealer-Cluster-c074_684c12bbc9a4c11f.dmg`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：DMG 挂载展示内嵌背景图文引导绕过 Gatekeeper

* **行为序列与强迫交互**：
  1. 受害者下载并双击挂载伪装为常见应用或浏览器更新的 `684c12bbc9a4c11f.dmg` 磁盘映像。
  2. Finder 挂载窗口直接渲染样本内嵌的深色背景引导图，通过醒目的两步图示指导受害者避免常规双击拦截，而是采用「右键点击 → 点击 Open（打开）」方式手动触发 macOS Gatekeeper 的用户例外启动路径。
* **真实诱骗原话 / 界面文案**：

> **【DMG 挂载窗口内嵌背景图文案（本样本实提）】**
> * `"Installer"`（安装程序）
> * `"1 STEP. RIGHT CLICK"`（第 1 步：右键点击）
> * `"2 STEP. CLICK \"OPEN\""`（第 2 步：点击「打开」）
>
> **【原文转述话术】**
> * 挂载窗口或安装向导以品牌更新或安装引导图文提示「右键点击打开 / 仍要打开」，诱导用户自行绕过系统未签名侧载拦截。

![阶段 1 实景（本样本实提原图，SHA-256 前缀 684c12bbc9a4）：黑底安装引导背景图，顶部显示 Installer 大标题，下方深色圆角矩形框内分列 1 STEP. RIGHT CLICK 与 2 STEP. CLICK "OPEN" 诱导用户手动绕过 Gatekeeper](../../assets/samples/macos/684c12bbc9a4_dmg_background.png)

#### 阶段 2：引导进入系统设置放行未公证载荷

* **行为序列与强迫交互**：
  1. 当 macOS 系统默认弹出未验证开发者的阻止提示后，攻击引导链要求受害者打开「系统设置 → 隐私与安全性」面板，点击「仍要打开（Open Anyway）」人工放行未公证安装包。
  2. 完成人工放行后，隐藏在镜像内部的主载荷随即获得执行权限。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 界面向导提示用户在系统阻止运行后进入「隐私与安全性」设置面板点击「仍要打开」以放行主载荷。

![阶段 2 实景（同行为序列官方系统界面参照）：macOS 系统设置「隐私与安全性」面板，展示应用来源选项、未验证应用被阻止提示及「Open Anyway（仍要打开）」放行按钮](../../assets/samples/macos/ref_official_apple_privacy_security_pane.png)

#### 阶段 3：放行执行后伪装系统组件索取管理员密码与持久化驻留

* **行为序列与强迫交互**：
  1. 主载荷突破 Gatekeeper 侧载防线并启动后，随即转入本地提权与 TCC 权限驻留阶段。
  2. 在同序列攻击行为中，恶意载荷常伪装成系统级组件弹出系统变更授权密码框，诱导受害者输入账户密码以允许更改，进而写入持久化守护进程并收割敏感凭据。
* **真实诱骗原话 / 界面文案**：

> **【同行为序列系统提权授权弹窗参照文案】**
> * `"com.apple.audio.driver2 wants to make changes. Enter your password to allow this."`（`com.apple.audio.driver2` 想要进行更改。输入您的密码以允许此操作。）

![阶段 3 实景（同行为序列实验室参照）：macOS 系统授权弹窗，伪装为 com.apple.audio.driver2 请求更改并提示输入密码以写入持久化守护进程](../../assets/samples/macos/ref_lab_objsee_coldroot_daemon_auth.png)

---

### 真实样本静态逆向与代码对抗特征

* **封装与静态对抗形态**：样本整体体积 `415,133` 字节，内层载荷字符串经编译期加密或封装于 UDIF 压缩块内，静态扫描二进制层面未直接暴露明文弹窗语句。
* **图像像素承载诱导文本**：样本直接将绕过指引（`"Installer"`、`"1 STEP. RIGHT CLICK"`、`"2 STEP. CLICK \"OPEN\""`）绘制在 DMG 挂载窗口背景图片中，借视觉引导替代可审计的控件文本树，后续提权及窃密弹窗则延迟至人工放行后的运行期触发。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本篇为基于本地持久化实样与内嵌资产提取的独立剖析档案（无新增外部网页报道链接；关联总览见 [权限诱骗（Android无障碍与macOS）及macOS密码框诱骗分类与占比总梳理](../../%5B%E9%AB%98%E5%8D%B1%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%5D%20Permission%20Inducement/%5B%E6%80%BB%E8%A7%88%5D%20%E6%9D%83%E9%99%90%E8%AF%B1%E9%AA%97%EF%BC%88Android%E6%97%A0%E9%9A%9C%E7%A2%8D%E4%B8%8EmacOS%EF%BC%89%E5%8F%8AmacOS%E5%AF%86%E7%A0%81%E6%A1%86%E8%AF%B1%E9%AA%97%E5%88%86%E7%B1%BB%E4%B8%8E%E5%8D%A0%E6%AF%94%E6%80%BB%E6%A2%B3%E7%90%86.md)）。
* **真实下载样本**：
  * MalwareBazaar 样本归档：`https://bazaar.abuse.ch/sample/684c12bbc9a4c11f6efa6ef8d9639f48a106c8dd3b7c6105e3f752f276cd6690/`
  * 完整 SHA-256：`684c12bbc9a4c11f6efa6ef8d9639f48a106c8dd3b7c6105e3f752f276cd6690`
  * 本地总库归档：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/MacStealer-Cluster-c074_684c12bbc9a4_684c12bbc9a4c11f6efa6ef8d9639f48a106c8dd3b7c6105e3f752f276cd6690.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/MacStealer-Cluster-c074_684c12bbc9a4c11f.dmg`
