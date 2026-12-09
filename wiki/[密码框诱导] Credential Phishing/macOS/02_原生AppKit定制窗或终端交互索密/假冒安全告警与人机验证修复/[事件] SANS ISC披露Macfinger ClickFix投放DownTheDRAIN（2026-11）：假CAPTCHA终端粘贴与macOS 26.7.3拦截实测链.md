# [事件] SANS ISC 披露 Macfinger ClickFix 投放 DownTheDRAIN（2026-11）：假 CAPTCHA 终端粘贴与 macOS 26.7.3 拦截实测链

* **攻击类型**：社会工程命令执行（ClickFix 假 CAPTCHA 剪贴板劫持） · 加密资产窃取与信息窃密（macOS Infostealer）
* **活跃时间与地区**：2026 年 11 月 11 日捕获样本，11 月 13 日披露（SANS ISC Diary 33518；溯源至 2026 年 8 月 Huntress 披露样本及 9 月 Macfinger 活动） · 全球 macOS 用户（于运行 macOS 26.7.3 的 Mac mini 实机验证） · 载荷被拦截前产生 4 次 C2 POST 回连
* **涉事软件与样本**：
  * **恶意家族**：`DownTheDRAIN` 信息窃取木马（通过 Macfinger ClickFix 活动分发）
  * **假 CAPTCHA 诱饵域名**：`quill-kraee-um2gf[.]pro`
  * **载荷托管与 C2 地址**：
    * Bash 安装脚本：`hxxp[:]//45.150.32[.]130/37339606cba4522a?force=1`
    * arm64 Mach-O 载荷：`hxxp[:]//45.150.32[.]130/4be1066a49e75?force=1`
    * C2 通信地址：`hxxp[:]//171.22.131[.]24:8133/api/t`
  * **伪装落盘路径**：`$HOME/Library/Caches/com.apple.update`
  * **样本 SHA-256 哈希**：
    * Bash 安装脚本（5,011 字节）：`58e503cc2e6aacc6bdba54f40a7edebf7a5362bef0a9039769baaba8c472c4db`
    * 远端下载 arm64 Mach-O 载荷（35,143,984 字节）：`8b5026d841aa93758ec3cb55c276f84d3ec1cf459810e0d9aa5624e2776f2fcd`
    * 落盘 arm64 Mach-O 载荷 `com.apple.update`（34,957,760 字节）：`c34cc30cb1cff5c47d77e62a3ba63e9a183989ec1ccdf7929beb1bcae0d41f23`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：网页假 CAPTCHA 人机校验诱骗

* **行为序列与强迫交互**：
  1. 2026 年 11 月 11 日，受害者在 Safari 浏览器访问受感染站点时，页面背景被虚化并加载来自 Macfinger 域名 `quill-kraee-um2gf[.]pro` 的仿冒 reCAPTCHA 安全校验框。
  2. 校验框以站点安全防护为由诱导受害者点击“I'm not a robot”复选框，从而触发后续剪贴板写入与指引弹窗。
* **真实诱骗原话 / 界面文案**：

> **【假人机校验界面文案】**
> * `"Bot Protection"`（机器人防护）
> * `"One second for site security"`（请稍候一秒以完成站点安全检测）
> * `"I'm not a robot"`（我不是机器人）

![阶段 1 实景（报告原图）：Safari 浏览器中加载的 Macfinger 假 Bot Protection / reCAPTCHA 页面](../../../../assets/report_screenshots/p1_perm/isc-sans-edu-a2897b558c_a590313f.png)

#### 阶段 2：ClickFix 分步指引诱导打开终端粘贴运行

* **行为序列与强迫交互**：
  1. 用户点击复选框后，页面弹出蓝色标题的“Verification Steps”交互指引卡片，同时在后台将恶意终端指令写入剪贴板。
  2. 卡片按步骤要求受害者按下 `Command + Space` 打开 Spotlight 搜索，输入 `Terminal` 回车启动终端，再按 `Command + V` 粘贴剪贴板命令并回车执行。
* **真实诱骗原话 / 界面文案**：

> **【假验证弹窗 ClickFix 分步指令文案】**
> * `"Complete these Verification Steps"`（完成以下验证步骤）
> * `"1. Press ⌘ Command + Space to open Spotlight Search."`（1. 按下 Command + Space 打开聚焦搜索。）
> * `"2. Type \"Terminal\" and press ↵ Return."`（2. 输入“Terminal”并按回车键。）
> * `"3. In opened Terminal, paste the command ( ⌘ Command + V ) and press ↵ Return."`（3. 在打开的终端中粘贴命令（Command + V）并按回车键。）
> * `"You will observe and agree:"`（您将看到并同意：）
> * `"I am not a robot - reCAPTCHA Verification ID: 322121*"`（我不是机器人 - reCAPTCHA 验证编号：322121*）

![阶段 2 实景（报告原图）：诱导受害者通过 Spotlight 打开 Terminal 并粘贴剪贴板命令的 ClickFix 验证弹窗](../../../../assets/report_screenshots/p1_perm/isc-sans-edu-a2897b558c_b9540a2e.png)

#### 阶段 3：Bash 脚本拉取 35 MB 载荷并伪装系统更新落盘

* **行为序列与强迫交互**：
  1. 受害者在终端执行粘贴命令后，终端输出绿色假验证成功提示以掩人耳目，同时从 `hxxp[:]//45.150.32[.]130/37339606cba4522a?force=1` 拉取 5,011 字节的 Bash 安装脚本。
  2. 安装脚本进一步从 `hxxp[:]//45.150.32[.]130/4be1066a49e75?force=1` 下载 35,143,984 字节的 `arm64` Mach-O 窃密载荷 `DownTheDRAIN`，将其伪装为系统更新组件写入 `$HOME/Library/Caches/com.apple.update`（落盘体积 34,957,760 字节）。
* **真实诱骗原话 / 界面文案**：

> **【终端伪装回显文案】**
> * `"✓ Verification successful"`（✓ 验证成功）

#### 阶段 4：C2 回连尝试与 macOS 26.7.3 原生拦截实测结果

* **行为序列与强迫交互**：
  1. 落盘载荷运行后向 `hxxp[:]//171.22.131[.]24:8133/api/t` 发起 4 次 HTTP POST 回连请求；按 Huntress 先前对同族样本的分析，该木马内置 `DRAIN` 功能，可在未受阻断的主机上识别多种加密货币钱包地址并将资产重定向至攻击者控制的钱包。
  2. 在运行 macOS 26.7.3 的测试 Mac mini 上，系统内置防护在敏感数据外传前触发拦截，弹出安全告警阻断 `com.apple.update` 运行并将其自动移入废纸篓（Trash）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 4 实景（报告原图）：终端显示伪装验证成功回显的同时，macOS 26.7.3 原生防护弹出告警拦截 com.apple.update 并移入废纸篓](../../../../assets/report_screenshots/p1_perm/isc-sans-edu-a2897b558c_b2aa3a5b.png)

---

### 真实样本静态逆向与代码对抗特征

* **两阶段下载与单架构 Mach-O 载荷**：通过含 `?force=1` 查询参数的直连 IP 地址依次拉取 5 KB 单行超长文本 Bash 安装器与约 35 MB 的 64 位 `arm64` Mach-O 可执行文件；下载原始文件（35,143,984 字节）与落盘副本（34,957,760 字节）体积与 SHA-256 哈希不同，体现落盘时对二进制结构或尾部进行了修改处理。
* **加密货币抽干核心函数（`DRAIN`）**：结合 Huntress（2026 年 8 月）针对同类样本的逆向分析，木马内含 `DRAIN` 功能模块，用于识别受害主机上的多种加密货币钱包地址并将资金转移重定向至攻击者钱包，该特征也是 SANS ISC 将其命名为 `DownTheDRAIN` 的依据。
* **系统路径仿冒与非标端口通信**：载荷将自身写入用户缓存路径 `$HOME/Library/Caches/com.apple.update` 以规避目录写权限门槛并伪装系统更新进程，并通过 TCP 8133 端口的 `/api/t` 接口回传状态。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Macfinger ClickFix campaign sends DownTheDRAIN infostealer for macOS - SANS ISC](https://isc.sans.edu/diary/Macfinger+ClickFix+campaign+sends+DownTheDRAIN+infostealer+for+macOS/33518)
