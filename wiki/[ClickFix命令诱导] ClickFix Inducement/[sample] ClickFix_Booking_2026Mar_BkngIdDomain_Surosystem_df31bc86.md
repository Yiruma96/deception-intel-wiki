# [sample] ClickFix_Booking_2026Mar_BkngIdDomain_Surosystem_df31bc86（仿 Booking.com 假人机验证剪贴板投毒实样）

* **攻击类型**：ClickFix 命令诱导 / 社会工程学剪贴板劫持 / 品牌仿冒
* **活跃时间与地区**：2026-03-28 首次捕获（样本台账记录）· 面向全球英文酒店从业者及终端用户；单包独立静态样本（19,821 字节）
* **涉事软件与样本**：仿冒平台 Booking.com（`booking.com`）；原始交付文件名台账记录为 `bkng-id2958572165912.com.html`（台账关联域 `surosystem[.]net`，本地解包源码采用同源隐蔽路径 `/wXz3eMKh7MHhLrpvUxB1jfCeD-aDrlArB4OXuD_ohZo`）；恶意家族 `ClickFix-Booking-FakeCaptcha`；SHA-256 `df31bc8662984ef8204c422a2f99cd2480dac2c998058181dde3f4dfcfc0558e`；本地归档 `样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Web/malicious_samples/raw_archives/ClickFix-Booking-FakeCaptcha_df31bc866298_df31bc8662984ef8204c422a2f99cd2480dac2c998058181dde3f4dfcfc0558e.zip` 与解包载荷 `样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Web/malicious_samples/payloads/ClickFix-Booking-FakeCaptcha_df31bc8662984ef8.html`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒界面加载与地域门控

* **行为序列与强迫交互**：
  1. 受害者进入伪装为 Booking.com 安全校验的网页后，页面首先通过禁用缓存元数据抑制本地留证，并向隐蔽控制端接口异步请求待投毒命令与核验编号。
  2. 若后端返回受限状态，页面将直接呈现地域拒绝访问提示，以此过滤非目标区域的分析节点。
* **真实诱骗原话 / 界面文案**：

> **【假安全检测加载提示】**
> * "Checking if you are human. This may take a few seconds."（正在检查您是否为人类，这可能需要几秒钟。）
> * "booking.com needs to review the security of your connection before proceeding."（booking.com 需要在继续之前检查您的连接安全性。）
>
> **【地域门控拦截提示】**
> * "Access Denied / This service is not available in your region."（拒绝访问 / 该服务在您所在地区不可用。）

#### 阶段 2：假人机验证触发与剪贴板写入

* **行为序列与强迫交互**：
  1. 预加载动画结束后，页面展示“我不是机器人”复选框并附带伪造的平台合规页脚。
  2. 受害者勾选复选框后，脚本立即在后台将远端下发的恶意命令写入系统剪贴板，同时向后端上报主机信息与访问来源。
* **真实诱骗原话 / 界面文案**：

> **【假人机验证复选框界面】**
> * "Verify you are human by completing the action below."（完成下方操作以验证您是人类。）
> * "I'm not a robot"（我不是机器人）
> * "Platform performance and security booking"（平台性能与安全由 booking 提供）

#### 阶段 3：诱导开启运行框与快捷键执行

* **行为序列与强迫交互**：
  1. 验证容器随即展开三步键盘指引弹窗，要求受害者使用快捷键打开 Windows 运行对话框、粘贴并回车确认。
  2. 页面同步展示带有核验编号的虚假文本回执，掩盖剪贴板已被替换为恶意命令的事实。
* **真实诱骗原话 / 界面文案**：

> **【三步快捷键运行引导】**
> * "To better prove you are not a robot, please:"（为更好地证明您不是机器人，请执行：）
> * "1. Press & hold the Windows Key + R."（1. 按住 Windows 键 + R。）
> * "2. In the verification window, press Ctrl + V."（2. 在验证窗口中按 Ctrl + V。）
> * "3. Press Enter on your keyboard to finish."（3. 按键盘上的 Enter 键完成。）
> * "You will observe and agree: \"I am not a robot - Booking Verification ID: 146820\""（您将看到并同意：“我不是机器人 - Booking 验证 ID：146820”）
> * "Perform the steps above to finish verification."（请执行以上步骤完成验证。）

#### 阶段 4：剪贴板兜底劫持与远控投递

* **行为序列与强迫交互**：
  1. 页面注册全局复制事件监听，在用户手动复制任意内容时覆写剪贴板为预设载荷。
  2. 受害者在系统运行框执行命令后，触发关联远控载荷下载与主机持久化入侵。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **防缓存留证与动态指令解耦**：页面头部配置 `no-cache`、`no-store` 与 `Expires: 0` 元标签防止静态留档；恶意命令行不直接写死于页面文本中，而是通过同源相对路径在加载期动态拉取并校验地域状态（本地解包样本不含密码输入表单）。
* **双路径剪贴板写入与事件劫持**：结合离屏只读表单域复制与全局 `copy` 事件拦截机制，确保用户无论是点击复选框还是手动尝试复制均会获得攻击者指令；同时挂载右键事件监听与异步会话上报接口，记录受害者域名、来源页及终端指纹。
* **防御缓解要点**：在终端侧对浏览器剪贴板写入后紧邻呼出 `Win + R` 运行窗口执行外壳指令的行为进行上下文拦截，并在网关层阻断未知动态指令下发接口。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本篇为基于本地实样直接逆向重构的独立样本档案，无新增外部权威网页报道；关联主事件档案：[[[事件] Booking.com I Paid Twice酒店后台住客投诉跳转ClickFix植入PureRAT]]
* **真实下载样本**：
  * 样本来源池：`MalwareBazaar_Live_2026`（SHA-256：`df31bc8662984ef8204c422a2f99cd2480dac2c998058181dde3f4dfcfc0558e`）
  * 本地压缩归档：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Web/malicious_samples/raw_archives/ClickFix-Booking-FakeCaptcha_df31bc866298_df31bc8662984ef8204c422a2f99cd2480dac2c998058181dde3f4dfcfc0558e.zip`
  * 本地解包载荷：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Web/malicious_samples/payloads/ClickFix-Booking-FakeCaptcha_df31bc8662984ef8.html`
