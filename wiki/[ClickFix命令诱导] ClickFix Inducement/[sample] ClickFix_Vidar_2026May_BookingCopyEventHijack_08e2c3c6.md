# [sample] ClickFix_Vidar_2026May_BookingCopyEventHijack_08e2c3c6（2026-05-23 仿 Booking.com 假人机校验动态剪贴板劫持实样）

* **攻击类型**：ClickFix 命令诱导（剪贴板投毒与社会工程学执行） · 仿冒人机校验叠加服务端动态载荷与全局复制事件拦截
* **活跃时间与地区**：2026-05-23 首次捕获（`MalwareBazaar_Live_2026`） · 面向 Booking.com 平台及浏览器端用户；原档案未披露具体受害国家、感染量及涉案金额
* **涉事软件与样本**：
  * **诱饵样本与仿冒品牌**：`captcha.htm`（体积 `17,054` 字节）；仿冒 `Booking.com` 品牌标识（引用相对路径 `captcha_data/Booking.com_Logo.svg.png`、`captcha_data/bookingcom-1.svg`）
  * **恶意家族**：`ClickFix-Vidar-Booking`（情报归因关联 `Vidar` 窃密器）
  * **动态接口与资源路径**：`<meta name="csrf-token">` 令牌校验、`/get_captcha_text`、`/captcha_click`（静态 HTML 未硬编码外网域名与命令行）
  * **SHA-256**：`08e2c3c69cb72b54b53778ff187b6d26839157c4dfc92829ff8083a56002430b`
  * **本地样本总库路径**：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Web/malicious_samples/raw_archives/ClickFix-Vidar-Booking_08e2c3c69cb7_08e2c3c69cb72b54b53778ff187b6d26839157c4dfc92829ff8083a56002430b.zip`；`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Web/malicious_samples/payloads/ClickFix-Vidar-Booking_08e2c3c69cb72b54.htm`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒品牌加载与预检状态掩护

* **行为序列与强迫交互**：
  1. 受害者打开伪造的 `captcha.htm` 页面后，脚本先隐藏核心表单并展示 `1,500` 毫秒加载动画，随后淡入仿冒 `Booking.com` 标识与“检查是否为人类”校验框，模拟 Cloudflare/主流站点的安全核验流程。
* **真实诱骗原话 / 界面文案**：

> **【仿 Booking.com 安全校验加载页文案】**
> * `"Checking if you are human"`（英语，网页标题：“正在检查您是否为人类”）
> * `"Checking if you are human. This may take a few seconds."`（英语，预加载提示：“正在检查您是否为人类。这可能需要几秒钟。”）
> * `"Verify you are human by completing the action below."`（英语，主引导语：“请完成以下操作以验证您是人类。”）
> * `"I'm not a robot"`（英语，复选框标签：“我不是机器人”）
> * `"booking.com needs to review the security of your connection before proceeding."`（英语，底部说明：“booking.com 需要在继续之前审查您的连接安全性。”）

#### 阶段 2：点击触发服务端动态取码与指引弹窗展开

* **行为序列与强迫交互**：
  1. 用户点击复选框后，页面切换为加载旋转状态，向同源接口发起 `/get_captcha_text` 请求并经 `POST /captcha_click` 上报点击事件，由服务端按会话实时下发待注入文本，避免在静态源码中暴露载荷特征。
  2. 约 `500` 毫秒后展开 `#verify-window` 操作说明卡片，并动态生成 6 位数字验证编号及 16 位十六进制 `Ray ID` 以增强真实感。
* **真实诱骗原话 / 界面文案**：

> **【点击后弹窗与系统运行框操作指令】**
> * `"Verification Steps"`（英语，步骤标题：“验证步骤”）
> * `"To better prove you are not a robot, please:"`（英语：“为更好地证明您不是机器人，请执行：”）
> * `"1. Press & hold the Windows Key + R."`（英语：“1. 按住 Windows 键 + R。”）
> * `"2. In the verification window, press Ctrl + V."`（英语：“2. 在验证窗口中，按 Ctrl + V。”）
> * `"3. Press Enter on your keyboard to finish."`（英语：“3. 按键盘上的 Enter 键完成。”）
> * `"You will observe and agree:"` / `"✅ \"I am not a robot – Booking Verification ID: 664483\""`（英语：“您将看到并同意：✅ ‘我不是机器人 – Booking 验证编号：664483’”）
> * `"Perform the steps above to finish verification."` / `"Verify"`（英语：“请执行上述步骤以完成验证。” / 按钮：“验证”）

#### 阶段 3：全局复制事件劫持与端侧运行框诱导执行

* **行为序列与强迫交互**：
  1. 页面除利用临时隐藏文本域写入剪贴板外，还向全局注册 `copy` 事件监听，阻断用户常规复制操作并将剪贴板内容强制覆写为服务端下发的 `captchaText`。
  2. 用户按弹窗提示按下 `Win + R`、`Ctrl + V` 并回车，即在系统“运行”框中脱离浏览器沙箱执行外部载荷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段独立对话（操作完全承接阶段 2 引导并依赖系统运行框完成）。

#### 阶段 4：下游窃密载荷投递边界

* **行为序列与强迫交互**：
  1. 原档案将本样本归属为 `ClickFix-Vidar-Booking` 家族（关联 `Vidar` 窃密器分发链路）；因二阶段命令由服务端动态接口返回，本地 `17,054` 字节静态 HTML 样本中不包含具体载荷链接或二进制主体。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **服务端动态下发与源码隐匿架构**：静态 HTML 内不硬编码命令行解释器或外部下载 URL，而是依赖 `<meta name="csrf-token">` 配合 `/get_captcha_text` 与 `/captcha_click` 在运行期获取载荷；源码内残留俄语开发注释（如 `// ==== Берём из <meta> CSRF-токен...` 与 `// Перехват события copy, чтобы гарантированно вставить наш captchaText`）。
* **剪贴板写入与事件覆盖机制**：页面同时实现隐藏 `<textarea>` 写入逻辑与全局 `document.addEventListener('copy', ...)` 拦截回调，通过阻止默认复制行为并写入 `captchaText` 确保剪切板内容被稳定替换；针对此类设计，防御侧需在浏览器运行期监控非用户主动触发的剪贴板写入/劫持行为，并与系统运行框拉起进程链实施联合阻断。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本案为基于本地落地实样的静态逆向分析档案；关联背景可参见 `wiki/[ClickFix命令诱导] ClickFix Inducement/[事件] ClickFix 假Booking.com酒店客服订单异常与住客二次盗刷攻击.md`）。
* **真实下载样本**：
  * **来源池**：`MalwareBazaar_Live_2026`（家族分类：`ClickFix-Vidar-Booking`；原始文件名 `captcha.htm`）
  * **SHA-256**：`08e2c3c69cb72b54b53778ff187b6d26839157c4dfc92829ff8083a56002430b`
  * **本地样本总库路径**：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Web/malicious_samples/raw_archives/ClickFix-Vidar-Booking_08e2c3c69cb7_08e2c3c69cb72b54b53778ff187b6d26839157c4dfc92829ff8083a56002430b.zip`；`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Web/malicious_samples/payloads/ClickFix-Vidar-Booking_08e2c3c69cb72b54.htm`
