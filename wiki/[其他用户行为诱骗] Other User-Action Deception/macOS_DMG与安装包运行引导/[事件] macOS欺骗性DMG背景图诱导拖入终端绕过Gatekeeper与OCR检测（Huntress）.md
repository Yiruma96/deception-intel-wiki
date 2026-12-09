# [事件] macOS欺骗性DMG背景图诱导拖入终端绕过Gatekeeper与OCR检测（Huntress）

* **攻击类型**：社会工程与权限绕过 · 欺骗性 DMG 安装器诱导绕过 Gatekeeper
* **活跃时间与地区**：2025—2026 年（报告发布于 2026-06-10） · 面向全球 macOS 用户 · 报告援引数据指出 2025 年新披露 macOS 恶意软件中超过 65% 为信息窃取木马（Infostealers）
* **涉事软件与样本**：伪装品牌包括 Arc 浏览器、Chrome Setup、CleanMyMac 及标注 `TNT` / `CRACKED` 的破解软件；关联恶意家族包括 AMOS、Poseidon、Odyssey、MacSync；投放载体以 `.dmg` 磁盘镜像、隐藏 `.background` 目录背景图、`.scpt`（AppleScript）脚本及刻意错拼文件名（如 `Terminl`）为主

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：SEO 投毒与破解站引流下载假冒 DMG

* **行为序列与强迫交互**：
  1. 攻击者通过搜索引擎优化（SEO）投毒劫持热门软件下载搜索结果，或在种子站点与破解软件论坛投放仿冒 Arc 浏览器、Chrome Setup、CleanMyMac 及破解工具的恶意链接。
  2. 为规避 `.pkg` 安装包更严格的签名与审核要求，攻击者普遍采用 `.dmg` 磁盘镜像交付；用户下载并双击后，系统将其作为虚拟卷挂载于 `/Volumes`。
* **真实诱骗原话 / 界面文案**：

> **【破解软件站伪装借口（原文引述）】**
> * `"cracked apps can't be notarized"`（破解应用无法通过公证）

#### 阶段 2：DMG 隐藏背景图与文件名指令诱导绕过 Gatekeeper

* **行为序列与强迫交互**：
  1. 挂载后的 Finder 窗口渲染隐藏 `.background` 目录中的高仿品牌引导图，或直接将操作步骤编码进文件名，引导用户主动绕过 Apple Gatekeeper 拦截。
  2. 报告归类出三类典型交互变体：① 背景图分步指导用户“右键点击 + 打开”、前往系统设置手动放行，或打开终端并将恶意文件拖入终端按回车运行（常见于 AMOS、Poseidon、Odyssey、MacSync）；② 直接将诱导指令写入文件名（如 `Drag to Terminal` 及刻意错拼的 `Terminl`）；③ 借破解软件名义标注 `Open Gatekeeper friendly` 弱化警觉。
* **真实诱骗原话 / 界面文案**：

> **【假冒 CleanMyMac 安装器背景图原话（见下方报告原图）】**
> * `"STEP 1 — Right click"`（第一步：右键点击）
> * `"STEP 2 — Click \"Open\""`（第二步：点击“打开”）
>
> **【恶意 DMG 背景图与文件名编码指令】**
> * `"Drag to Terminal"`（拖入终端）
> * `"Open Gatekeeper friendly"`（以 Gatekeeper 友好方式打开）

![阶段 2 实景（报告原图）：伪装 CleanMyMac 的欺骗性 DMG 背景图分步引导用户右键并点击“打开”以绕过 Gatekeeper](../../assets/report_screenshots/p1_perm/www-huntress-com-b76125f555_9d458735.png)

#### 阶段 3：终端触发执行与快速凭据收割

* **行为序列与强迫交互**：
  1. 用户按引导将图标拖入 Terminal 并回车（或手动覆写 Gatekeeper 限制）后，终端自动填入挂载卷内恶意路径并立即执行载荷。
  2. 窃密木马通常放弃传统持久化驻留，以短平快模式窃取钥匙串密码、浏览器 Cookie、认证令牌与加密货币钱包资产并外传至控制服务器。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **欺骗结构特征**：恶意 `.dmg` 借助隐藏 `.background` 目录嵌入高保真操作指引图，并结合 `.scpt` 脚本与错拼文件名规避传统基于静态字符串或进程启动后的滞后查杀。
* **挂载期前置检测机制**：Huntress 提出将检测时机前移至镜像挂载瞬间——通过 Endpoint Security 捕获 `VIRTUAL` 类型挂载事件，检视镜像内是否存在 `.background` 目录，并利用 Apple Vision 框架对背景图执行 OCR 文本识别，结合诱导话术词库与文件名模糊匹配、`.scpt` 扩展名筛查，在载荷运行前即触发告警与卸载处置。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Huntress (2026-06-10) — Deceptive Installers: How Fake Apps Target macOS](https://www.huntress.com/blog/deceptive-installers-macos-infostealers)
