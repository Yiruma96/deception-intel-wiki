# [sample] ClickFix_macOS_GitHubDarkMode_DMG_or_Bash_AMOS_202509_0cc15a50（2025-09 仿 GitHub 暗黑下载页双轨投递 AMOS 实样）

* **攻击类型**：Web 仿冒钓鱼与 ClickFix 命令诱导 · 高仿 GitHub Dark 下载页引导终端粘贴命令或运行未受信任 DMG
* **活跃时间与地区**：2025-09-08 首次捕获（`live_malwarebazaar`） · 面向 macOS 开发者群体；原档案未披露具体受害国家、感染量及涉案金额
* **涉事软件与样本**：
  * **诱饵样本与仿冒品牌**：`Download for macOS — DMG or via bash.htm`（体积 `9,418` 字节）；仿冒 `GitHub` 暗黑风格界面与 `Verified Publisher` 徽章
  * **恶意家族**：`AmosStealer-ClickFix`（关联 `AMOS` / Atomic macOS Stealer 情报背景）
  * **外联与投递端点（已去活）**：一键复制命令行内置 Base64 编码脚本地址（解码为 `hxxps://bonoud[.]com/get1/install[.]sh`）；DMG 下载地址 `hxxps://eetrailer[.]com/get[.]php?call=gitzap`（`>= 15.0`）与 `hxxps://eetrailer[.]com/get[.]php?call=gitzap_s`（`<= 15.0`）；页脚引用官方 `docs.github.com` 与 `github.com/site/` 合法链接提升可信度
  * **SHA-256**：`0cc15a5078a1722888a43d709b1311ac1367c140e6f7e76ce1c59c71d68352d7`
  * **本地样本总库路径**：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/macOS/malicious_samples/raw_archives/AmosStealer-ClickFix_0cc15a5078a1_0cc15a5078a1722888a43d709b1311ac1367c140e6f7e76ce1c59c71d68352d7.zip`；`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/macOS/malicious_samples/payloads/AmosStealer-ClickFix_0cc15a5078a17228.htm`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：高仿 GitHub 暗黑开发者下载页引流

* **行为序列与强迫交互**：
  1. 受害开发者跳转至高仿 GitHub Dark 视觉风格的 macOS 下载着陆页（复刻 `#0d1117`/`#161b22` 深色配色、Octocat 矢量图标与“已验证发布者”徽章），页面底部嵌入真实的 `GitHub, Inc.` 官方文档与隐私政策链接以降低戒备。
* **真实诱骗原话 / 界面文案**：

> **【仿 GitHub 下载页顶部与页脚权威伪装文案】**
> * `"Download for macOS — DMG or via bash"`（英语，网页标题：“macOS 下载 — DMG 或通过 bash”）
> * `"Download for macOS"` / `"Verified Publisher"`（英语，主标题与徽章：“macOS 下载” / “已验证发布者”）
> * `"© 2025 GitHub, Inc."`（英语，页脚版权伪装文本）

#### 阶段 2：提供“终端命令”与“分版本 DMG”双轨选项

* **行为序列与强迫交互**：
  1. 页面提供“Terminal installation（终端安装）”与“Download .dmg file（按 macOS 15.0 及以上或以下版本下载）”双轨路径，将终端单行命令包装为面向“高级用户”的快捷方案，诱导复制 `#cmd` 只读输入框内容。
  2. 点击 `Copy` 按钮后，脚本调用 `navigator.clipboard.writeText`（兼容回退至 `document.execCommand("copy")`）将经过 Base64 遮蔽的远程脚本拉取指令写入剪贴板，并将按钮文本短时切换为 `"✓ Copied"`。
* **真实诱骗原话 / 界面文案**：

> **【双轨分发卡片与一键复制文案】**
> * `"Terminal installation"` / `"Advanced users can perform installation with a single terminal command."`（英语：“终端安装” / “高级用户可通过单条终端命令完成安装。”）
> * `"Copy"` / `"✓ Copied"`（英语，按钮文本：“复制” / “✓ 已复制”）
> * `"Download .dmg file"` / `"For macOS 15.0 and newer"` / `"Download dmg >= 15.0"`（英语：“下载 .dmg 文件” / “适用于 macOS 15.0 及更高版本”）
> * `"For macOS older than 15.0"` / `"Download dmg <= 15.0"`（英语：“适用于低于 macOS 15.0 的版本”）

#### 阶段 3：演示视频辅助诱导终端执行与交出设备密码

* **行为序列与强迫交互**：
  1. 两种安装方式下方均嵌入自动循环演示视频（`/media/terminal.mp4` 与 `/media/dmg.mp4`）及编号操作步骤，引导用户在 macOS Terminal 中粘贴执行命令（或将解压文件拖入终端），并在后续提示输入本机设备密码完成“安装确认”。
* **真实诱骗原话 / 界面文案**：

> **【终端与 DMG 分步引导及套密话术】**
> * `"Installation via Terminal command"` -> `"1. Copy the installation command above."` / `"2. Open the terminal on your device and paste the command, then press the \"Return\" button."` / `"3. Enter your device password and confirm the installation."`（英语：“通过终端命令安装：1. 复制上方安装命令。2. 在设备上打开终端并粘贴命令，然后按 Return 键。3. 输入您的设备密码并确认安装。”）
> * `"Installation via DMG"` -> `"1. Install the .dmg file using the button above."` / `"2. Open the .dmg installer and move the file from the left window to any convenient directory on your device."` / `"3. Open a terminal and transfer the file you extracted in the last step into it."` / `"4. Press the \"Return\" button, then enter your device password (if you don't have a password, leave the field blank)."`（英语：“通过 DMG 安装：……3. 打开终端并将上一步提取的文件拖入其中。4. 按 Return 键，然后输入您的设备密码……”）

#### 阶段 4：远端载荷投递边界

* **行为序列与强迫交互**：
  1. 用户执行粘贴指令后，终端解码地址并从 `bonoud[.]com/get1/install[.]sh` 拉取执行后续脚本（或经 `eetrailer[.]com` 下发 DMG）。本地 `9,418` 字节样本仅为纯 HTML 着陆页，远端二阶段窃密二进制未落入本文件字节范围，家族归属依据原档案与父事件上下文关联至 `AMOS`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **前端权威元素复用与视觉仿冒**：页面以 GitHub Dark 变量体系构建开发者信任界面，并直接嵌入指向 `github.com/site/` 与 `docs.github.com/en` 的真实外链掩护恶意下载入口。
* **Base64 命令遮蔽与剪贴板回退设计**：命令行中的下载源域经 Base64 编码隐藏以逃避用户直觉审查，配合异步 Clipboard API 与 `execCommand("copy")` 双层写入保障复制成功率；防御侧应识别非官方 GitHub 域名渲染同类开发下载 UI、检测剪贴板写入含 Base64 解码与远程下载语义的终端命令并阻断终端拖拽/粘贴执行外部脚本。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本案为基于本地落地网页实样的静态逆向档案；关联背景可参见 `wiki/[ClickFix命令诱导] ClickFix Inducement/[事件] Atomic macOS Stealer（AMOS）假破解与Terminal粘贴绕过Gatekeeper窃密.md`）。
* **真实下载样本**：
  * **来源池**：`live_malwarebazaar`（家族分类：`AmosStealer-ClickFix`；原始文件名 `Download for macOS — DMG or via bash.htm`）
  * **SHA-256**：`0cc15a5078a1722888a43d709b1311ac1367c140e6f7e76ce1c59c71d68352d7`
  * **本地样本总库路径**：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/macOS/malicious_samples/raw_archives/AmosStealer-ClickFix_0cc15a5078a1_0cc15a5078a1722888a43d709b1311ac1367c140e6f7e76ce1c59c71d68352d7.zip`；`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/macOS/malicious_samples/payloads/AmosStealer-ClickFix_0cc15a5078a17228.htm`
