# [sample] ClickFix 2026-03 Booking.com 假人机校验页与动态指令拉取及全局复制劫持实样（d4e28d5c）

* **攻击类型**：ClickFix 命令诱导 · 仿冒商旅品牌假人机校验与动态剪贴板劫持
* **活跃时间与地区**：首次捕获日期 `2026-03-18`（来源：MalwareBazaar 在野样本）· 原档案未披露具体受害地区、感染规模及涉案金额
* **涉事软件与样本**：仿冒在线酒店预订平台 `Booking.com` 安全校验页（页面引用品牌徽标文件 `Booking.com_Logo.svg.png`、`bookingcom-1.svg`，关联情报域标签 `asmweosiqsaaw-com`）；关联恶意家族 `Booking-ClickFix-FakeCaptcha`；内嵌相对交互端点 `/l3d-kv_qScKajgzv0J9338d_hVejwkj2IigQ9JDMsPU`（GET 指令拉取与 POST 遥测通知）；SHA-256 `d4e28d5cfe20cb35af70f03deb0855247fdc388108163d1c733beb49cb849c53`（文件大小 `19,648` 字节；本地样本总库路径：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/raw_archives/Booking-ClickFix-FakeCaptcha_d4e28d5cfe20_d4e28d5cfe20cb35af70f03deb0855247fdc388108163d1c733beb49cb849c53.zip`、`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/payloads/Booking-ClickFix-FakeCaptcha_d4e28d5cfe20cb35.html`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：假借 Booking.com 安全审查展示等待加载页

* **行为序列与强迫交互**：
  1. 受害者（典型指向酒店商户或预订业务访问者）打开仿冒 `Booking.com` 品牌标识的验证页面，页面加载后立即在后台向同源动态接口发起命令拉取请求。
  2. 若服务端判定访问者位于屏蔽区域或不符合目标条件（返回 `blocked` 状态），页面展示区域访问拒绝提示并中止交互；若验证通过，则延迟切换至人机校验复选框界面。
* **真实诱骗原话 / 界面文案**：

> **【假安全审查加载与拦截界面文案】**
> * `"Checking if you are human"`（“正在检查您是否为真人”）
> * `"Checking if you are human. This may take a few seconds."`（“正在检查您是否为真人。这可能需要几秒钟。”）
> * `"Access Denied"` / `"This service is not available in your region."`（“拒绝访问” / “此服务在您所在地区不可用。”）
> * `"booking.com needs to review the security of your connection before proceeding."`（“在继续操作前，booking.com 需要审查您连接的安全性。”）
> * `"Platform performance and security booking"`（“平台性能与安全保障 booking”）

#### 阶段 2：诱导勾选“我不是机器人”触发隐藏剪贴板写入

* **行为序列与强迫交互**：
  1. 页面加载动画结束后显示仿冒 Turnstile/reCAPTCHA 风格的复选框控件，并附带虚假的隐私协议文本链接。
  2. 受害者点击 `#checkbox` 复选框后，脚本在不可见的临时表单控件中选中并复制预先从服务端拉取的恶意命令，同时向后端接口回传访问域名、来源页、`User-Agent` 与核验 ID 等遥测信息（脚本注释为 Telegram 通知上报）。
* **真实诱骗原话 / 界面文案**：

> **【假人机勾选框界面文案】**
> * `"Verify you are human by completing the action below."`（“请完成以下操作以验证您是真人。”）
> * `"Verifying..."` -> `"I'm not a robot"`（“正在验证……” -> “我不是机器人”）
> * `"Confidentiality"` / `"Terms and Conditions"`（“保密协议” / “条款与条件”）

#### 阶段 3：展开验证步骤引导在运行框粘贴并回车执行

* **行为序列与强迫交互**：
  1. 勾选框切换为旋转状态并将容器扩展为分步指导窗口 `#verify-window`。
  2. 界面明确指示受害者按 `Win + R` 调出 Windows 运行对话框，随后按 `Ctrl + V` 粘贴剪贴板内容并按 `Enter` 回车完成验证，同时展示带有动态 6 位验证码的伪确认字符串以消除用户疑虑；此外，页面注册全局 `copy` 事件监听，防止用户手动复制操作带出非预期内容。
* **真实诱骗原话 / 界面文案**：

> **【ClickFix 运行框操作诱导文案】**
> * `"Verification Steps"`（“验证步骤”）
> * `"To better prove you are not a robot, please:"`（“为进一步证明您不是机器人，请：”）
> * `"1. Press & hold the Windows Key + R."`（“1. 按住 Windows 键 + R。”）
> * `"2. In the verification window, press Ctrl + V."`（“2. 在验证窗口中按 Ctrl + V。”）
> * `"3. Press Enter on your keyboard to finish."`（“3. 按键盘上的 Enter 键完成验证。”）
> * `"You will observe and agree:"` / `✅ "I am not a robot - Booking Verification ID: <6位数字，占位 146820>"`（“您将看到并同意：” / `✅ "我不是机器人 - Booking 验证编号：<6位数字>"`）
> * `"Perform the steps above to finish verification."` / `"Verify"`（“请执行上述步骤以完成验证。” / “验证”）

#### 阶段 4：二阶段远控/窃密载荷落地与业务盗刷风险

* **行为序列与强迫交互**：
  1. 受害者执行剪贴板中的动态命令后，系统在后台加载对应阶段的恶意载荷，触发窃密木马或远控植入。
  2. 结合同系列酒店业 ClickFix 攻击脉络，攻击者借此窃取酒店后台凭证与住客预订信息，进而实施进一步欺诈；本单包 HTML 本身不含硬编码的二阶段执行载荷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **指令云端解耦与地理/沙箱围栏**：
  * HTML 源码中命令变量初始为空字符串，仅在页面初始化阶段通过异步请求向相对端点拉取 JSON 响应中的命令文本与核验编号，若受限则返回拦截标识。该机制使静态扫描无法直接从落地页提取 PowerShell、`mshta` 等二阶段特征串。
* **交互触发与全局剪贴板覆盖**：
  * 勾选动作触发隐藏文本框选区复制并同步上报访问上下文；脚本同时监听文档级 `copy` 事件并阻止默认复制行为，强制向剪贴板写入服务端下发内容，并绑定 `contextmenu` 监听事件辅助排查抑制。
* **品牌视觉伪装与动态标识生成**：
  * 页面嵌入 `Booking.com` 标志与风格化 Ray ID（客户端随机生成 16 位十六进制串），将主流 CDN/云安全人机校验样式与商旅品牌信誉结合以降低受害者戒备。
* **防御判定要点**：针对“无真实第三方验证码 SDK 引用 + 仿冒品牌人机校验 DOM + 点击即写入剪贴板并诱导 `Win + R` 按键序列”的静态与交互特征，可在浏览器端直接阻断非官方验证域的剪贴板劫持行为。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇为 MalwareBazaar 在野样本单包实测逆向归档）
* **真实下载样本**：
  * MalwareBazaar 样本检索（SHA-256：`d4e28d5cfe20cb35af70f03deb0855247fdc388108163d1c733beb49cb849c53`）：[bazaar.abuse.ch/sample/d4e28d5cfe20cb35af70f03deb0855247fdc388108163d1c733beb49cb849c53/](https://bazaar.abuse.ch/sample/d4e28d5cfe20cb35af70f03deb0855247fdc388108163d1c733beb49cb849c53/)
  * 样本总库归档（原始加密归档）：[Booking-ClickFix-FakeCaptcha_d4e28d5cfe20_d4e28d5cfe20cb35af70f03deb0855247fdc388108163d1c733beb49cb849c53.zip](file:///C:/my_huawei/端安全检测智能体/样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/raw_archives/Booking-ClickFix-FakeCaptcha_d4e28d5cfe20_d4e28d5cfe20cb35af70f03deb0855247fdc388108163d1c733beb49cb849c53.zip)
  * 样本总库归档（解包载荷）：[Booking-ClickFix-FakeCaptcha_d4e28d5cfe20cb35.html](file:///C:/my_huawei/端安全检测智能体/样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/payloads/Booking-ClickFix-FakeCaptcha_d4e28d5cfe20cb35.html)
  * 调研语料本地路径：[d4e28d5cfe20cb35af70f03deb0855247fdc388108163d1c733beb49cb849c53.html](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/d4e28d5cfe20cb35/d4e28d5cfe20cb35af70f03deb0855247fdc388108163d1c733beb49cb849c53.html)
