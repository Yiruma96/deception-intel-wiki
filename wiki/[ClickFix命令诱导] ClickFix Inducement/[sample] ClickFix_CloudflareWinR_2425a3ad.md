# [sample] ClickFix_CloudflareWinR_2425a3ad（多语言动态仿冒 Cloudflare 假人机验证 ClickFix 实样）

* **攻击类型**：ClickFix 命令诱导 / 社会工程学剪贴板劫持 / 动态品牌仿冒
* **活跃时间与地区**：2026-09-06 首次捕获 · 面向英语及俄语地区 Windows 用户（内置双语自适应字典）；单包独立静态样本（24,538 字节）
* **涉事软件与样本**：仿冒平台 Cloudflare（支持借 URL `site` 参数动态替换显示域名）；恶意家族 `ClickFix-Cloudflare`；原始交付文件名 `index.html`；借用外部图标接口 `www[.]google[.]com/s2/favicons`；远控载荷域名 `installjournaltrace[.]nocheat[.]sbs`；SHA-256 `2425a3adb4c10c341cc4ffd9f05d04e819975409b3bcc85b92152ccfdeceb79c`；本地归档 `样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/raw_archives/ClickFix-Cloudflare_2425a3adb4c1_2425a3adb4c10c341cc4ffd9f05d04e819975409b3bcc85b92152ccfdeceb79c.zip` 与解包载荷 `样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/payloads/ClickFix-Cloudflare_2425a3adb4c10c34.html`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：动态域名与双语安全验证页伪装

* **行为序列与强迫交互**：
  1. 页面加载后自动检测用户浏览器语言偏好切换英文或俄语界面，并借助公开 Favicon 接口动态拉取品牌图标，配合内联 SVG 构造 Cloudflare 安全核验视觉效果。
* **真实诱骗原话 / 界面文案**：

> **【双语假安全检测提示】**
> * "Checking if you are human. This may take a few seconds." / "Проверяем, что вы человек. Это может занять несколько секунд."（正在检查您是否为人类，这可能需要几秒钟。）
> * "needs to review the security of your connection before proceeding." / "должен проверить безопасность вашего соединения перед продолжением."（需要在继续之前检查您的连接安全性。）

#### 阶段 2：复选框点击触发剪贴板隐藏注入

* **行为序列与强迫交互**：
  1. 预加载完成后页面显示“我不是机器人”复选框；用户点击即通过离屏只读文本框将后台配置项中的隐蔽命令写入剪贴板，同时挂载全局复制拦截保障载荷不被覆盖。
* **真实诱骗原话 / 界面文案**：

> **【双语假人机验证复选框】**
> * "Verify you are human by completing the action below." / "Подтвердите, что вы человек, выполнив действие ниже."（完成下方操作以验证您是人类。）
> * "I'm not a robot" / "Я не робот"（我不是机器人）

#### 阶段 3：分步键盘引导诱导运行框执行

* **行为序列与强迫交互**：
  1. 验证窗口随之展开并展示三步键盘指引及随机生成的六位验证码，驱使受害者在 Windows 运行框粘贴并执行剪贴板内的恶意指令。
* **真实诱骗原话 / 界面文案**：

> **【双语三步键盘运行指引】**
> * "Please complete the following CAPTCHA verification:" / "Чтобы доказать, что вы не робот:"（请完成以下 CAPTCHA 验证 / 为证明您不是机器人：）
> * "1. Press & hold the Windows Key + R." / "1. Удерживайте клавишу Windows + R."（1. 按住 Windows 键 + R。）
> * "2. In the verification window, press Ctrl + V." / "2. В окне проверки нажмите Ctrl + V."（2. 在验证窗口中按 Ctrl + V。）
> * "3. Press Enter on your keyboard to finish." / "3. Нажмите Enter для завершения."（3. 按 Enter 键完成。）
> * "I am not a robot - reCAPTCHA Verification ID: 146820" / "Я не робот — ID проверки reCAPTCHA: "（我不是机器人 - reCAPTCHA 验证 ID：146820）

#### 阶段 4：两段式临时文件中转与隐藏执行

* **行为序列与强迫交互**：
  1. 受害者回车确认后，命令先将远程拉取表达式写入系统临时目录文本文件，随后静默拉起无窗口且绕过执行策略的脚本解释器读取并执行 `installjournaltrace[.]nocheat[.]sbs` 上的后续载荷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **套件化多语言架构与开发溯源**：HTML 声明 `<html lang="ru">` 并保留俄语开发配置注释（`НАСТРОЙКА КОМАНДЫ (СКРЫТАЯ)`，意为“隐藏命令配置”），通过结构化 `I18N` 字典与 URL 参数解析实现跨目标动态仿冒与双语适配。
* **零本地图片依赖与品牌借用**：经由公开 Favicon 服务接口与 FontAwesome CDN 动态加载安全验证视觉元素，降低静态图像指纹命中率。
* **两段式临时文件中转执行机制**：命令行不直接以单行方式下载执行，而是拆分为外壳写入临时文本文件后再由隐藏脚本解释器读入求值，以此规避单行静态命令行检测策略。
* **防御缓解要点**：监测跨页面剪贴板写入后即刻由系统运行框创建外壳进程并向临时目录写入脚本中转执行的行为模式，同时对 `installjournaltrace[.]nocheat[.]sbs` 实施出站封禁。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本篇为基于本地实样直接逆向重构的独立样本档案，无新增外部权威网页报道；关联主事件档案：[[[事件] 假Cloudflare Turnstile人机验证倒计时弹窗诱按Win+R粘贴执行StealC]]
* **真实下载样本**：
  * 样本来源池：`MalwareBazaar_Live_2026`（SHA-256：`2425a3adb4c10c341cc4ffd9f05d04e819975409b3bcc85b92152ccfdeceb79c`）
  * 本地压缩归档：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/raw_archives/ClickFix-Cloudflare_2425a3adb4c1_2425a3adb4c10c341cc4ffd9f05d04e819975409b3bcc85b92152ccfdeceb79c.zip`
  * 本地解包载荷：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/payloads/ClickFix-Cloudflare_2425a3adb4c10c34.html`
