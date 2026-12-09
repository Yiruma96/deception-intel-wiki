# [sample] Web 2026-04 PureHVNC 动态指令接口 ClickFix 假人机校验 HTML 实样（894e0c11）

* **攻击类型**：ClickFix 命令诱导 · 仿冒商旅品牌假人机校验与高熵动态 API 剪贴板注入
* **活跃时间与地区**：首次捕获日期 `2026-04-24`（来源：MalwareBazaar 在野样本）· 原档案未披露具体受害地区、感染规模及涉案金额
* **涉事软件与样本**：仿冒在线预订平台 `Booking.com` 安全校验页（页面引用相对资源路径 `/booking.com_files/Booking.com_Logo.svg.png`、`/booking.com_files/bookingcom-1.svg`、`/booking.com_files/all.min.css` 及 `/webfonts/fa-solid-900.woff2` 等）；关联恶意家族 `PureHVNC-ClickFix-Dynamic`（MalwareBazaar 情报标签归因 `PureHVNC`、`booking`、`halfmillion-iq-com`、`nisuwyyyqsafdas-com`）；内嵌同源高熵路径 `/KWwf4yRNETqNAFJKPoRVEos9C10-1HrzbjhTVo3Yr2jbFeRgUKH?get_command=1`（GET 取码与 POST 遥测上报）；SHA-256 `894e0c11f59eef69877f17ec6b36cd603313b353cf38bb15f8abb77a5f5f7f08`（文件大小 `20,092` 字节；本地样本总库路径：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Web/malicious_samples/raw_archives/PureHVNC-ClickFix-Dynamic_894e0c11f59e_894e0c11f59eef69877f17ec6b36cd603313b353cf38bb15f8abb77a5f5f7f08.zip`、`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Web/malicious_samples/payloads/PureHVNC-ClickFix-Dynamic_894e0c11f59eef69.html`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒商旅安全校验页加载与区域条件筛选

* **行为序列与强迫交互**：
  1. 受害者（典型针对酒店客服或预订后台人员）经钓鱼跳转打开 `Checking if you are human` 验证页面，页面头部设置了禁止缓存元标记以防本地留存取证。
  2. 页面初始化阶段立即异步请求高熵相对接口 `?get_command=1`；若服务端返回 `blocked` 状态，则显示区域访问受限提示 `#blocked-message` 并中止后续交互；若校验通过，则完成预加载动画并切换至可勾选的人机复选框（`step1`），同时客户端生成随机 16 位十六进制 `Ray ID`。
* **真实诱骗原话 / 界面文案**：

> **【仿 Booking.com 安全审查加载与区域拦截文案】**
> * `"Checking if you are human"`（英语，网页标题：“正在检查您是否为真人”）
> * `"Checking if you are human. This may take a few seconds."`（英语，预加载提示：“正在检查您是否为真人。这可能需要几秒钟。”）
> * `"Access Denied"` / `"This service is not available in your region."`（英语，受限拦截提示：“拒绝访问” / “此服务在您所在地区不可用。”）
> * `"Verify you are human by completing the action below."`（英语，主引导语：“请完成以下操作以验证您是真人。”）
> * `"Verifying..."` / `"I'm not a robot"`（英语，状态切换文案：“正在验证...” / “我不是机器人”）
> * `"Confidentiality"` / `"Terms and Conditions"`（英语，伪装协议链接：“保密协议” / “条款与条件”）
> * `"booking.com needs to review the security of your connection before proceeding."` / `"Platform performance and security booking"`（英语，页脚说明：“booking.com 需要在继续操作前审查您连接的安全性。” / “平台性能与安全保障 booking”）

#### 阶段 2：点击复选框静默写入剪贴板并回传访客遥测

* **行为序列与强迫交互**：
  1. 受害者点击 `#checkbox` 控件后，脚本将预先从高熵接口拉取的 `command` 通过临时不可见文本域复制至系统剪贴板，若尚未取得有效命令则弹出 `Command not available` 警告。
  2. 与此同时，脚本通过 `POST` 向同一高熵端点回传访问域名、来源页（`referrer`）、`User-Agent` 与 `verification_id` 遥测通知，并在约 `500` 毫秒后展开指引卡片 `#verify-window`。
* **真实诱骗原话 / 界面文案**：

> **【点击后扩展状态与错误兜底弹窗】**
> * `"Verification Steps"`（英语，步骤状态标题：“验证步骤”）
> * `"Command not available"`（英语，未拉取到命令时的前端 `alert` 提示：“命令不可用”）

#### 阶段 3：分步引导运行框执行与全局复制事件拦截

* **行为序列与强迫交互**：
  1. 展开后的引导窗口展示动态核验编号（页面占位 `146820`）及三步按键提示，诱导受害者依次按下 `Win + R`、`Ctrl + V` 与 `Enter`；点击 `Verify` 按钮后控件短暂切换为完成图标（`step3`）并在 1 秒后还原为初始框。
  2. 脚本同步挂载全局 `copy` 事件拦截器（兼容标准 `clipboardData` 与 IE `window.clipboardData`）持续覆写剪贴板，并注册 `contextmenu` 监听器记录右键调试日志（`Context menu prevented`）。
* **真实诱骗原话 / 界面文案**：

> **【ClickFix 运行框操作诱导文案】**
> * `"To better prove you are not a robot, please:"`（英语：“为更好地证明您不是机器人，请：”）
> * `"1. Press & hold the Windows Key + R."`（英语：“1. 按住 Windows 键 + R。”）
> * `"2. In the verification window, press Ctrl + V."`（英语：“2. 在验证窗口中按 Ctrl + V。”）
> * `"3. Press Enter on your keyboard to finish."`（英语：“3. 按键盘上的 Enter 键完成。”）
> * `"You will observe and agree:"` / `"✅ \"I am not a robot - Booking Verification ID: <动态编号，占位 146820>\""`（英语：“您将看到并同意：✅ ‘我不是机器人 – Booking 验证编号：<动态编号>’”）
> * `"Perform the steps above to finish verification."` / `"Verify"`（英语：“请执行上述步骤以完成验证。” / 按钮：“验证”）
> * `"Successfully."`（英语，完成态提示：“已成功。”）

#### 阶段 4：后台植入隐藏桌面远控载荷边界

* **行为序列与强迫交互**：
  1. 按关联事件与 MalwareBazaar 情报标签归因，受害者在系统运行框执行动态命令后将落地 `PureHVNC` 隐藏虚拟桌面远控木马，用于接管企业或酒店后台会话及窃取凭证。
  2. 本地 `20,092` 字节 HTML 实样本身仅包含异常回退占位串 `"echo 'Test command'"`，未硬编码外部域名或二阶段载荷二进制体。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **反缓存与高熵动态指令下发**：
  * 页面头部显式声明 `no-cache, no-store, must-revalidate`、`Pragma: no-cache` 与 `Expires: 0`，配合随机高熵同源接口（`?get_command=1`）按会话实时获取命令行并支持服务端 `blocked` 状态分流，规避静态关键字扫描与脱机沙箱复现。
* **多通道剪贴板覆写与行为上报**：
  * 除点击时借助隐藏 `<textarea>` 执行复制外，全局 `copy` 事件处理器可在任意复制交互中覆写剪贴板并输出调试日志（`Global copy intercepted...`），同步经 `sendTelegramNotification()` 上报宿主环境上下文以便攻击者追踪受害终端。
* **情报归属与静态边界**：
  * `halfmillion-iq[.]com`、`nisuwyyyqsafdas[.]com` 与 `PureHVNC` 家族标签源自 MalwareBazaar 情报元数据；样本自身不包含 `<input type="password">` 密码框或硬编码外联 URL。
* **防御判定要点**：针对“反缓存人机验证页 + 同源接口拉取后立即劫持剪贴板 + `Win + R` 按键序列引导”模式，浏览器端可拦截高风险剪贴板写入并结合运行框进程创建监控进行二次阻断。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无（本篇为基于原档案与本地实样的单包逆向分析档案；关联事件脉络参见 `wiki/[ClickFix命令诱导] ClickFix Inducement/[事件] Booking.com I Paid Twice酒店后台住客投诉跳转ClickFix植入PureRAT.md`）
* **真实下载样本**：
  * MalwareBazaar 样本检索（SHA-256：`894e0c11f59eef69877f17ec6b36cd603313b353cf38bb15f8abb77a5f5f7f08`）：[bazaar.abuse.ch/sample/894e0c11f59eef69877f17ec6b36cd603313b353cf38bb15f8abb77a5f5f7f08/](https://bazaar.abuse.ch/sample/894e0c11f59eef69877f17ec6b36cd603313b353cf38bb15f8abb77a5f5f7f08/)
  * 样本总库归档（原始加密归档）：[PureHVNC-ClickFix-Dynamic_894e0c11f59e_894e0c11f59eef69877f17ec6b36cd603313b353cf38bb15f8abb77a5f5f7f08.zip](file:///C:/my_huawei/端安全检测智能体/样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Web/malicious_samples/raw_archives/PureHVNC-ClickFix-Dynamic_894e0c11f59e_894e0c11f59eef69877f17ec6b36cd603313b353cf38bb15f8abb77a5f5f7f08.zip)
  * 样本总库归档（解包载荷）：[PureHVNC-ClickFix-Dynamic_894e0c11f59eef69.html](file:///C:/my_huawei/端安全检测智能体/样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Web/malicious_samples/payloads/PureHVNC-ClickFix-Dynamic_894e0c11f59eef69.html)
  * 调研语料本地路径：[894e0c11f59eef69877f17ec6b36cd603313b353cf38bb15f8abb77a5f5f7f08.html](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/894e0c11f59eef69/894e0c11f59eef69877f17ec6b36cd603313b353cf38bb15f8abb77a5f5f7f08.html)
