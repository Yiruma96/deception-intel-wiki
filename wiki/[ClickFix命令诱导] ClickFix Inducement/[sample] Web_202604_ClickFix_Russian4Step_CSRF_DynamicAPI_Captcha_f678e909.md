# [sample] Web 2026-04 俄语开发 4 步状态机 CSRF 保护 ClickFix 假人机校验 HTML 实样（f678e909）

* **攻击类型**：ClickFix 命令诱导 · 仿冒商旅品牌假人机校验与服务端动态剪贴板劫持
* **活跃时间与地区**：首次捕获日期 `2026-04-25`（来源：MalwareBazaar 在野样本）· 原档案未披露具体受害地区、感染规模及涉案金额
* **涉事软件与样本**：仿冒在线预订平台 `Booking.com` 安全校验页（页面引用相对路径徽标 `../files/Booking.com_Logo.svg.png`、`../files/bookingcom-1.svg`，外链 `hxxps://static[.]cloudflareinsights[.]com/beacon[.]min[.]js/v8c78df7c7c0f484497ecbca7046644da1771523124516` 与 `cdnjs[.]cloudflare[.]com` FontAwesome 6.5.0 样式）；关联恶意家族 `ClickFix-ServerSide-DynamicAPI`；MalwareBazaar 情报关联标签 `185-107-74-215`、`45-227-254-10`、`bksju-com`、`bksnb-com`；同源交互端点 `/get_captcha_text`、`POST /captcha_click`（含 `<meta name="csrf-token">` 令牌字段）；SHA-256 `f678e909972aa6e57156b7543bed6e10438621a76b738d20f58a79e3455b6c17`（文件大小 `25,230` 字节；本地样本总库路径：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Web/malicious_samples/raw_archives/ClickFix-ServerSide-DynamicAPI_f678e909972a_f678e909972aa6e57156b7543bed6e10438621a76b738d20f58a79e3455b6c17.zip`、`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Web/malicious_samples/payloads/ClickFix-ServerSide-DynamicAPI_f678e909972aa6e5.html`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒品牌连接安全预检与复选框淡入

* **行为序列与强迫交互**：
  1. 受害者访问关联涉诈或被黑站点（如情报标签指向的 `bksju[.]com` / `bksnb[.]com`）后，跳转进入仿冒 `Booking.com` 品牌样式的人机校验落地页。
  2. 页面载入后先隐藏核心交互窗并展示约 `1,500` 毫秒加载动画与预检提示，随后淡入仿 Turnstile/reCAPTCHA 风格的勾选框（状态 `step1`）并客户端生成随机 16 位十六进制 `Ray ID`。
* **真实诱骗原话 / 界面文案**：

> **【仿 Booking.com 安全审查加载与勾选框文案】**
> * `"Checking if you are human"`（英语，网页标题：“正在检查您是否为真人”）
> * `"Checking if you are human. This may take a few seconds."`（英语，预加载提示：“正在检查您是否为真人。这可能需要几秒钟。”）
> * `"Verify you are human by completing the action below."`（英语，主引导语：“请完成以下操作以验证您是真人。”）
> * `"Verifying…"` / `"I'm not a robot"`（英语，状态切换文案：“正在验证…” / “我不是机器人”）
> * `"Confidentiality"` / `"Terms and Conditions"`（英语，伪装协议链接：“保密协议” / “条款与条件”）
> * `"booking.com needs to review the security of your connection before proceeding."` / `"Platform performance and security booking"`（英语，页脚说明：“booking.com 需要在继续操作前审查您连接的安全性。” / “平台性能与安全保障 booking”）

#### 阶段 2：点击触发 CSRF 门控的动态命令拉取与剪贴板写入

* **行为序列与强迫交互**：
  1. 受害者点击 `#checkbox` 复选框后，控件切换为等待动画（状态 `step2`），同时向同源接口发起 `GET /get_captcha_text` 异步请求以实时获取待执行命令行文本，并在页面内静默写入剪贴板。
  2. 随后脚本读取 `<meta name="csrf-token">` 向 `POST /captcha_click` 上报点击事件，并在约 `500` 毫秒后将核验框横向展开为分步指引窗口 `#verify-window`。
* **真实诱骗原话 / 界面文案**：

> **【点击后扩展状态标签】**
> * `"Verification Steps"`（英语，状态标题：“验证步骤”）

#### 阶段 3：分步引导系统运行框执行与全局复制劫持

* **行为序列与强迫交互**：
  1. 展开后的界面明确指导受害者按下 `Win + R` 调出 Windows 运行框，随后按 `Ctrl + V` 粘贴并按 `Enter` 回车完成验证，同时展示带随机 6 位验证编号的伪回显文本；点击底部 `Verify` 按钮后短暂切换为 `step3` 成功勾选图标，随后在 1 秒后复位回 `step1`。
  2. 脚本额外绑定文档级 `copy` 事件监听器，拦截默认复制行为并将剪贴板覆写为动态下发的 `captchaText`。
* **真实诱骗原话 / 界面文案**：

> **【ClickFix 运行框分步诱导文案】**
> * `"To better prove you are not a robot, please:"`（英语：“为更好地证明您不是机器人，请：”）
> * `"1. Press & hold the Windows Key + R."`（英语：“1. 按住 Windows 键 + R。”）
> * `"2. In the verification window, press Ctrl + V."`（英语：“2. 在验证窗口中按 Ctrl + V。”）
> * `"3. Press Enter on your keyboard to finish."`（英语：“3. 按键盘上的 Enter 键完成。”）
> * `"You will observe and agree:"` / `"✅ \"I am not a robot – Booking Verification ID: <6位随机数字，占位 000000>\""`（英语：“您将看到并同意：✅ ‘我不是机器人 – Booking 验证编号：<6位随机数字>’”）
> * `"Perform the steps above to finish verification."` / `"Verify"`（英语：“请执行上述步骤以完成验证。” / 按钮：“验证”）
> * `"Successfully."`（英语，完成态提示：“已成功。”）

#### 阶段 4：脱离浏览器执行与二阶段载荷落地边界

* **行为序列与强迫交互**：
  1. 受害者按指引在 Windows 运行对话框完成粘贴与回车后，脱离浏览器沙箱在系统侧执行外部下载或脚本载荷。
  2. 由于命令行由服务端接口动态返回，本单包 `25,230` 字节静态 HTML 文件中不包含硬编码的二阶段执行命令或恶意下载二进制。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **零静态载荷的动态 API 解耦设计**：
  * 源码中命令缓存变量初始化为空串，仅在用户触发复选框点击时经 `/get_captcha_text` 与 `/captcha_click`（附带 `X-CSRF-Token` 请求头）与后端交换载荷与埋点状态，使仅依赖 `powershell`、`mshta` 等静态关键字的正则扫描失效。
* **俄语注释残留与四步状态机**：
  * 脚本内保留俄语开发注释（如 `// ==== Берём из <meta> CSRF-токен и готовим переменные ====`、`// Функция для показа нужного шага (step0, step1, step2, step3)` 与 `// Перехват события copy, чтобы гарантированно вставить наш captchaText`），通过 `['step0','step1','step2','step3']` 驱动拟真交互流；另注样本尾部（614–1115 行）附带采集环境注入的 `#vimeo_tool` Shadow DOM 片段，属浏览器扩展残留而非核心诱导逻辑。
* **品牌与云安全信标拟真伪装**：
  * 结合 `Booking.com` 视觉标志、FontAwesome 图标库与 Cloudflare Web Analytics 信标（`beacon.min.js`）提升页面可信度，并以全局 `copy` 监听防止剪贴板内容被用户手动复制覆盖。
* **防御判定要点**：针对“仿人机验证界面 + 点击触发隐藏剪贴板写入/全局 `copy` 劫持 + `Win + R` / `Ctrl + V` 按键引导”的行为组合，可在浏览器层拦截非授权剪贴板覆写并联动终端运行框进程启动链阻断。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无（本篇为基于原档案与本地实样的单包逆向分析档案；关联事件脉络参见 `wiki/[ClickFix命令诱导] ClickFix Inducement/[事件] ClearFake 滥用BSC智能合约托管加密假Turnstile与ClickFix攻击.md`）
* **真实下载样本**：
  * MalwareBazaar 样本检索（SHA-256：`f678e909972aa6e57156b7543bed6e10438621a76b738d20f58a79e3455b6c17`）：[bazaar.abuse.ch/sample/f678e909972aa6e57156b7543bed6e10438621a76b738d20f58a79e3455b6c17/](https://bazaar.abuse.ch/sample/f678e909972aa6e57156b7543bed6e10438621a76b738d20f58a79e3455b6c17/)
  * 样本总库归档（原始加密归档）：[ClickFix-ServerSide-DynamicAPI_f678e909972a_f678e909972aa6e57156b7543bed6e10438621a76b738d20f58a79e3455b6c17.zip](file:///C:/my_huawei/端安全检测智能体/样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Web/malicious_samples/raw_archives/ClickFix-ServerSide-DynamicAPI_f678e909972a_f678e909972aa6e57156b7543bed6e10438621a76b738d20f58a79e3455b6c17.zip)
  * 样本总库归档（解包载荷）：[ClickFix-ServerSide-DynamicAPI_f678e909972aa6e5.html](file:///C:/my_huawei/端安全检测智能体/样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Web/malicious_samples/payloads/ClickFix-ServerSide-DynamicAPI_f678e909972aa6e5.html)
  * 调研语料本地路径：[f678e909972aa6e57156b7543bed6e10438621a76b738d20f58a79e3455b6c17.html](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/f678e909972aa6e5/f678e909972aa6e57156b7543bed6e10438621a76b738d20f58a79e3455b6c17.html)
