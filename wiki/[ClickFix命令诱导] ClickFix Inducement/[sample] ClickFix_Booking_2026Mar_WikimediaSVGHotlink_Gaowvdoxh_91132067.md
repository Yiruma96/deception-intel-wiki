# [sample] ClickFix_Booking_2026Mar_WikimediaSVGHotlink_Gaowvdoxh_91132067（仿 Booking.com 盗链官方徽标假验证 ClickFix 实样）

* **攻击类型**：ClickFix 命令诱导 / 社会工程学剪贴板劫持 / 品牌仿冒
* **活跃时间与地区**：2026-03-31 首次捕获 · 面向全球英文酒店行业及终端用户；单包独立静态样本（20,152 字节）
* **涉事软件与样本**：仿冒平台 Booking.com（`booking.com`）；恶意家族 `ClickFix-Booking-FakeCaptcha`；载荷外联域名 `gaowvdoxh[.]com`；盗链官方 SVG 徽标 `upload[.]wikimedia[.]org/wikipedia/commons/b/be/Booking[.]com_logo[.]svg`、`cdn[.]worldvectorlogo[.]com/logos/bookingcom-1[.]svg`；借用外部 CDN `cdn[.]jsdelivr[.]net/npm/disable-devtool`、`static[.]cloudflareinsights[.]com/beacon[.]min[.]js`；SHA-256 `911320677000b0c063912074729644699d29981cdbb2f5e5772a962aa7128cc2`；本地归档 `样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Web/malicious_samples/raw_archives/ClickFix-Booking-FakeCaptcha_911320677000_911320677000b0c063912074729644699d29981cdbb2f5e5772a962aa7128cc2.zip` 与解包载荷 `样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Web/malicious_samples/payloads/ClickFix-Booking-FakeCaptcha_911320677000b0c0.html`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：官方品牌徽标盗链与反调试初始化

* **行为序列与强迫交互**：
  1. 页面加载时直接盗链维基百科与第三方矢量图标库的 Booking.com 官方高清 SVG 徽标，并挂载合法统计探针营造企业级站点外观。
  2. 同步引入公共开发者工具检测脚本，一旦监测到调试面板开启即强制跳转至空白页以阻断静态分析。
* **真实诱骗原话 / 界面文案**：

> **【假安全检测加载提示】**
> * "Checking if you are human. This may take a few seconds."（正在检查您是否为人类，这可能需要几秒钟。）
> * "booking.com needs to review the security of your connection before proceeding."（booking.com 需要在继续之前检查您的连接安全性。）

#### 阶段 2：诱导点击复选框与多路径剪贴板投毒

* **行为序列与强迫交互**：
  1. 假人机验证控件呈现后，受害者点击“我不是机器人”复选框或窗口内的复制图标，页面随即在后台将硬编码的恶意命令写入剪贴板。
  2. 点击动作同时向后端 `/request/click/` 接口发送确认请求，记录受害者交互进度。
* **真实诱骗原话 / 界面文案**：

> **【假人机验证复选框界面】**
> * "Verify you are human by completing the action below."（完成下方操作以验证您是人类。）
> * "I'm not a robot"（我不是机器人）
> * "Platform performance and security booking"（平台性能与安全由 booking 提供）

#### 阶段 3：分步指引按 Win+R 粘贴执行

* **行为序列与强迫交互**：
  1. 控件展开验证弹窗并给出三步键盘操作说明，配合随机生成的六位核验编号与伪造确认文案，诱使受害者执行 `Win + R`、`Ctrl + V` 与 `Enter`。
* **真实诱骗原话 / 界面文案**：

> **【三步快捷键运行引导】**
> * "To better prove you are not a robot, please:"（为更好地证明您不是机器人，请执行：）
> * "1. Press & hold the Windows Key + R."（1. 按住 Windows 键 + R。）
> * "2. In the verification window, press Ctrl + V."（2. 在验证窗口中按 Ctrl + V。）
> * "3. Press Enter on your keyboard to finish."（3. 按键盘上的 Enter 键完成。）
> * "You will observe and agree: \"I am not a robot - Booking Verification ID: 146820\""（您将看到并同意：“我不是机器人 - Booking 验证 ID：146820”）
> * "Perform the steps above to finish verification."（请执行以上步骤完成验证。）

#### 阶段 4：隐藏终端执行远端载荷

* **行为序列与强迫交互**：
  1. 受害者回车确认后，最小化终端窗口在后台借助变量拼接重构内存拉取指令，从 `gaowvdoxh[.]com` 获取并执行第二阶段恶意脚本。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **零本地图片盗链与反分析防护**：直接热链外部白站官方 SVG 并嵌入 Cloudflare Insights 脚本使轻量静态页具备高仿真视觉信誉（样本不包含凭据窃取表单）；集成 `disable-devtool` 组件实现开发者工具打开即重定向清空页面的反调试机制。
* **多通道剪贴板投毒与字符拼接混淆**：综合复选框写入、复制按钮 API 调用与全局 `copy` 拦截保障剪贴板覆写稳定性；外传命令行采用窗口最小化与环境符号拼接方式调用远端载荷域 `gaowvdoxh[.]com` 并附加伪造检验文本注释以规避静态字符串匹配。
* **防御缓解要点**：监测非官方域名页面加载公开反调试组件并写入剪贴板的高危组合特征，在终端侧拦截剪贴板写入后由运行对话框拉起异常脚本解释器的执行链，并封禁 `gaowvdoxh[.]com`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本篇为基于本地实样直接逆向重构的独立样本档案，无新增外部权威网页报道；关联主事件档案：[[[事件] ClickFix 假Booking.com酒店客服订单异常与住客二次盗刷攻击]]
* **真实下载样本**：
  * 样本来源池：`MalwareBazaar_Live_2026`（SHA-256：`911320677000b0c063912074729644699d29981cdbb2f5e5772a962aa7128cc2`）
  * 本地压缩归档：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Web/malicious_samples/raw_archives/ClickFix-Booking-FakeCaptcha_911320677000_911320677000b0c063912074729644699d29981cdbb2f5e5772a962aa7128cc2.zip`
  * 本地解包载荷：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Web/malicious_samples/payloads/ClickFix-Booking-FakeCaptcha_911320677000b0c0.html`
