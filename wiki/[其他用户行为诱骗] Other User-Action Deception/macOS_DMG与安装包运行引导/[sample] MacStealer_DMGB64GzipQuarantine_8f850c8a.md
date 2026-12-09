# [sample] MacStealer（8f850c8a）：2.18 MB macOS DMG 镜像内嵌图文右键引导与 Base64+Gzip 隔离清除加载链

* **攻击类型**：macOS 侧载与权限绕过 · DMG 挂载图文拆解 Gatekeeper + 混淆 Bash 脚本清除隔离标记与二阶段载荷拉取
* **活跃时间与地区**：2025–2026 年 · 地区与具体感染规模未披露（面向 macOS 桌面端用户）
* **涉事软件与样本**：伪装安装包文件名 `MacSoftware_v3.46_1738507697837.dmg` · 恶意家族 `MacStealer-DMG` · 无代码签名（`id=N/A`） · 行为扫描命中通道特征 `Telegram` · 核心 DMG 载荷 SHA-256 `8f850c8a9e1c24f6bf1fead7f19fe472d8f57871e02aef9da94366474b9f47ef`（压缩体积 `2,181,529` 字节，解压体积 `2,172,928` 字节） · 外层归档 SHA-256 `947ffedd6287558352d27906bdfdec9be7eb0bbaf11c2d60bed6100a520a8f95` · 本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/MacStealer-DMG_8f850c8a9e1c_8f850c8a9e1c24f6bf1fead7f19fe472d8f57871e02aef9da94366474b9f47ef.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/MacStealer-DMG_8f850c8a9e1c24f6.dmg`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：正版软件伪装分发与 DMG 挂载视觉诱导

* **行为序列与强迫交互**：
  1. 攻击者将恶意镜像命名为 `MacSoftware_v3.46_1738507697837.dmg`，伪装为商业软件 `3.46` 版本安装盘进行分发。
  2. 受害者双击挂载 DMG 后，Finder 窗口直接渲染镜像内嵌的紫粉渐变背景大图，引导用户不要直接双击被 Gatekeeper 拦截的程序，而是按图所示分两步右键点击并选择上下文菜单中的 `Open`，人工绕过未公证应用拦截弹窗（若仍被拦截，则进一步诱导前往 macOS「隐私与安全性」设置面板点击「仍要打开」）。
* **真实诱骗原话 / 界面文案**：

> **【DMG 挂载背景图内置操作引导（实提画面）】**
> * `"1 STEP RIGHT CLICK"`（第 1 步：右键点击）
> * `"2 STEP CLICK \"OPEN\""`（第 2 步：点击「打开」）
> * 上下文菜单高亮项：`"Open"` / `"Open With"`（打开 / 打开方式）

![阶段 1 实景（本样本实提原图）：8f850c8a9e1c DMG 内嵌背景大图，分两步图文引导用户「1 STEP RIGHT CLICK」后「2 STEP CLICK "OPEN"」以人工绕过 Gatekeeper 拦截](../../assets/samples/macos/8f850c8a9e1c_dmg_background.png)

![阶段 1 实景（系统机制参照）：macOS 系统设置「隐私与安全性」面板中针对未验证开发者的阻止提示与「Open Anyway（仍要打开）」人工放行入口](../../assets/samples/macos/ref_official_apple_privacy_security_pane.png)

#### 阶段 2：Base64 解码混淆脚本与隔离标记清除

* **行为序列与强迫交互**：
  1. 受害者人工放行并触发 DMG 内的脚本逻辑后，内置 Bash 脚本运行 `_0xE()` 函数，利用 `base64 -d` 解码被混淆的字符串参数。
  2. 脚本随后执行下载与解包流程、通过 `chmod` 赋予后续文件可执行权限，并调用 `xattr -d com[.]apple[.]quarantine "$_0x4" 2>/dev/null` 强制抹除目标文件上的 macOS 隔离扩展属性，使后续载荷在启动时不再受 Gatekeeper 隔离校验限制。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向用户的界面话术（DMG 内无 `Info.plist` 或 `osascript` 明文弹窗文本；脚本内部仅含俄文开发注释 `# Запуска` 等，说明其下载、解包、设权、清除 `quarantine` 与静默启动流程）。

#### 阶段 3：静默启动二阶段远程载荷与外传准备

* **行为序列与强迫交互**：
  1. 清除隔离标志后，脚本丢弃控制台输出并静默拉起从远端下载解包的二阶段载荷（本 DMG 样本内部不含内层 Mach-O 可执行体，`inner_machos` 为空，核心窃密主体在运行期远程获取）。
  2. 静态行为特征扫描命中 `Telegram` 字符串（`0081;679dd8c1;Telegram;`）及 Safari/Notes/Telegram 应用数据采集与 Base64+Gzip 加载特征；具体的二阶段假系统密码弹窗或回传端点需在动态联网运行期进一步观测确认。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（本地静态层未提取到明文密码弹窗或用户交互提示语）。

---

### 真实样本静态逆向与代码对抗特征

* **DMG 镜像容器特征**：
  * 磁盘镜像总体积 `2,181,529` 字节，解压后有效载荷为 `2,172,928` 字节；`dmg.has_bg_image=true`（内嵌上述两步右键诱导背景图），`dmg.plists=[]`，`dmg.inner_machos=[]`，无内嵌 Mach-O 或代码签名。
  * 在部分标准工具未挂载 UDIF 的直接字节扫描下，外层文件头呈现全零魔数特征，静态明文观测面较低，但通过行为特征扫描可命中 `Telegram` 通道线索。
* **内嵌混淆 Bash 脚本与关键指令**：
  * Base64 字符串解码函数：`_0xE(){ echo "$(echo "$1" | base64 -d)" ... }`
  * 隔离属性抹除命令：`xattr -d com[.]apple[.]quarantine "$_0x4" 2>/dev/null`
  * 脚本内俄文注释片段：`# Запуска`（启动），注释自述包含下载、解包、赋可执行权限（`chmod`）、清除隔离属性并静默启动（屏蔽控制台输出）完整加载逻辑。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部权威网页报告（本案基于在野捕获样本本地静态逆向与 DMG 内层提取实证归档）
* **真实下载样本**：
  * 来源池：`live_malwarebazaar`（MalwareBazaar 在野捕获 macOS 样本）
  * 核心 DMG SHA-256：`8f850c8a9e1c24f6bf1fead7f19fe472d8f57871e02aef9da94366474b9f47ef`
  * 外层归档 SHA-256：`947ffedd6287558352d27906bdfdec9be7eb0bbaf11c2d60bed6100a520a8f95`
  * 本地样本总库路径：
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/MacStealer-DMG_8f850c8a9e1c_8f850c8a9e1c24f6bf1fead7f19fe472d8f57871e02aef9da94366474b9f47ef.zip`
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/MacStealer-DMG_8f850c8a9e1c24f6.dmg`
