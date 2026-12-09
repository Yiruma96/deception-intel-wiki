# [sample] ClickFix_ChromeCriticalVuln_d12447bc（假 Chrome 严重漏洞强制更新弹窗 ClickFix 实样）

* **攻击类型**：ClickFix 命令诱导 / 假浏览器更新恐吓 / 远端载荷投递
* **活跃时间与地区**：2026-07-20 首次捕获 · 面向全球英文 Windows Chrome 浏览器用户；单包独立静态样本（40,379 字节）
* **涉事软件与样本**：仿冒应用 Google Chrome（Chrome Security）；恶意家族 `ClickFix-ChromeVuln`；原始交付文件名 `index(2).html`；载荷投递外链 `hxxps://panychurasc0[.]com/ORIGINAL/13[.]exe`（拟态落盘文件名为 `ChromeSetup.exe`）；SHA-256 `d12447bc79fd6fe4548193f49cac80ce4f5adae8e52061621f2a82ce5d0a0693`；本地归档 `样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Web/malicious_samples/raw_archives/ClickFix-ChromeVuln_d12447bc79fd_d12447bc79fd6fe4548193f49cac80ce4f5adae8e52061621f2a82ce5d0a0693.zip` 与解包载荷 `样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Web/malicious_samples/payloads/ClickFix-ChromeVuln_d12447bc79fd6fe4.html`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：高危漏洞恐吓着陆页与品牌仿冒

* **行为序列与强迫交互**：
  1. 页面高仿 Google Chrome 安全中心界面，以红色闪烁警示徽章、CVE-2024-0519 漏洞说明及常见问答板块制造紧迫威胁感，诱导用户点击更新按钮。
* **真实诱骗原话 / 界面文案**：

> **【假 Chrome 严重漏洞警报】**
> * "Critical Security Alert / Chrome Security Update Required"（严重安全警报 / 需要更新 Chrome 安全补丁）
> * "A critical vulnerability has been discovered in your Chrome browser. Update immediately to protect your data and ensure safe browsing."（在您的 Chrome 浏览器中发现严重漏洞。请立即更新以保护您的数据并确保安全浏览。）
> * "Update Chrome Now"（立即更新 Chrome）

#### 阶段 2：模态窗假 reCAPTCHA 验证与剪贴板投毒

* **行为序列与强迫交互**：
  1. 用户点击更新按钮后弹出“安全验证”模态窗；勾选内嵌的假 reCAPTCHA 复选框时，脚本立即将预置更新命令写入系统剪贴板。
  2. 加载动画持续 1 秒后，界面故意显示网络错误提示，转而诱导用户采取手动操作修复。
* **真实诱骗原话 / 界面文案**：

> **【模态验证与伪造网络报错】**
> * "Security Verification Required"（需要安全验证）
> * "I'm not a robot"（我不是机器人）
> * "Network error, please follow the current steps to fix this:"（网络错误，请按照当前步骤修复：）

#### 阶段 3：按键动画教学诱导 Run 对话框执行

* **行为序列与强迫交互**：
  1. 验证窗动态展开三步图文指令并配有键盘按键动画，引导受害者依次按下 `Win + R`、`Ctrl + V` 与 `Enter` 以完成所谓安全补丁更新。
* **真实诱骗原话 / 界面文案**：

> **【三步图文按键引导】**
> * "1. Press Win + R"（1. 按 Win + R）
> * "2. Press CTRL + V"（2. 按 CTRL + V）
> * "3. Press Enter"（3. 按 Enter）

#### 阶段 4：隐藏终端下载伪 ChromeSetup.exe 并启动

* **行为序列与强迫交互**：
  1. 用户在运行框回车确认后，隐藏窗口下的终端脚本从 `panychurasc0[.]com` 下载远程可执行文件至系统临时目录，并重命名为 `ChromeSetup.exe` 静默启动执行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **高仿 Google 视觉生态与紧迫心理施压**：页面直接内嵌 SVG 图标与 Google Fonts 字体资源，并构造假安全统计数字及常见问题解答板块增强权威感（静态分析确认页面不含密码输入表单）。
* **命令双重存储与错误切换设计**：将待投毒终端指令同时绑定在样式自定义属性与脚本常量中，借点击假人机校验触发剪贴板 API 写入并延迟抛出“网络错误”以合理化后续手动执行要求。
* **静默落盘拟态架构**：载荷指令架构为在隐藏终端下抓取 `panychurasc0[.]com/ORIGINAL/13[.]exe` 并拟态存储为临时目录下的安装程序名后立即拉起，规避传统浏览器下载安全拦截。
* **防御缓解要点**：在浏览器前端拦截声称“系统更新/漏洞修复”却触发剪贴板写入及按键指导的页面逻辑，并在终端侧阻断从运行框拉起隐藏解释器下载远端可执行文件的异常链路。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本篇为基于本地实样直接逆向重构的独立样本档案，无新增外部权威网页报道；关联主事件档案：[[[事件] DriveSurge劫持数千网站弹出假Chrome报错更新页诱导ClickFix]]
* **真实下载样本**：
  * 样本来源池：`MalwareBazaar_Live_2026`（SHA-256：`d12447bc79fd6fe4548193f49cac80ce4f5adae8e52061621f2a82ce5d0a0693`）
  * 本地压缩归档：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Web/malicious_samples/raw_archives/ClickFix-ChromeVuln_d12447bc79fd_d12447bc79fd6fe4548193f49cac80ce4f5adae8e52061621f2a82ce5d0a0693.zip`
  * 本地解包载荷：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Web/malicious_samples/payloads/ClickFix-ChromeVuln_d12447bc79fd6fe4.html`
