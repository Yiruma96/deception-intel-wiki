# [sample] ClickFix_LummaStealer_FakeHCaptcha_AliOSS_Pennicle_HTML_93e3d9f2（假 hCaptcha 人机验证页剪贴板注入与阿里云新加坡 OSS 托管载荷实样）

* **攻击类型**：ClickFix 命令诱导（假人机验证弹窗与剪贴板脚本注入）
* **活跃时间与地区**：2024-11-17 首次捕获（MalwareBazaar） · 面向 Web 与 Windows 桌面端用户 · 单包体积 `4,473` 字节（`68` 行明文 HTML）；原档案未披露具体受害地区、感染量与涉案金额
* **涉事软件与样本**：
  * **伪装平台与交付文件**：仿冒 `hCaptcha` 人机校验页面（原始交付名 `step_finalized_hcaptcha-bot-checking.html`，页面标题 `Verify You're Not Bot Check`）
  * **恶意家族与归属情报**：`LummaStealer-hCaptcha-ClickFix`（外部情报将其归属 `LummaStealer` 投递链；关联母事件：`[事件] Lumma_Stealer假破解软件与Fake_CAPTCHA大面积窃密集群.md`）
  * **外联与托管端点（已去活）**：阿里云新加坡 OSS 载荷地址 `hxxps://storageinstance[.]oss-ap-southeast-1[.]aliyuncs[.]com/link/process/pennicle[.]txt`；徽标热链 `hxxps://cdn[.]worldvectorlogo[.]com/logos/hcaptcha-2[.]svg`
  * **SHA-256**：`93e3d9f27acfa81dc9e186f36a92a4e07a0a464874b5131d1f71268f312215fe`
  * **本地样本总库路径**：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Web/malicious_samples/raw_archives/LummaStealer-hCaptcha-ClickFix_93e3d9f27acf_93e3d9f27acfa81dc9e186f36a92a4e07a0a464874b5131d1f71268f312215fe.zip`；`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Web/malicious_samples/payloads/LummaStealer-hCaptcha-ClickFix_93e3d9f27acfa81d.html`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：假 hCaptcha 人机验证卡片展示

* **行为序列与强迫交互**：
  1. 受害者访问标题为 `Verify You're Not Bot Check` 的钓鱼页，页面居中渲染 `#initial-box` 仿冒校验卡片。
  2. 页面热链 `cdn[.]worldvectorlogo[.]com` 的 `hCaptcha` SVG 图标并搭配复选框 `#humanCheck` 与安全声明，降低受害者戒备。
* **真实诱骗原话 / 界面文案**：

> **【假 hCaptcha 人机验证卡片文案】**
> * `"Verify You're Not Bot Check"`（英语，页面标题：“人机校验验证”）
> * `"Please verify"` / `"I am human"` / `"hCaptcha"`（英语：“请验证” / “我是人类” / “hCaptcha”）
> * `"\"Verification helps keep our platform secure.\""`（英语：“‘验证有助于保障我们平台的安全。’”）

#### 阶段 2：点击卡片触发分段命令拼接与剪贴板写入

* **行为序列与强迫交互**：
  1. 点击 `#initial-box` 区域后，脚本将解释器路径与远程文本拉取逻辑拆分为多组常量（`step1`–`step3`、`cmdVar1`–`cmdVar4`）进行字符串拼接。
  2. 随即调用 `navigator.clipboard.writeText(powershellCommand)` 将指向阿里云 OSS 的远程执行命令写入系统剪贴板。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：切换键盘引导弹窗诱导 Win+R 执行

* **行为序列与强迫交互**：
  1. 剪贴板写入回调执行 `showVerificationSteps()`，隐藏初始卡片并展示黑色按键图标引导框 `#floating-box`。
  2. 界面分三步引导受害者按下 `Windows + R`、`CTRL + V` 与 `Enter` 完成人机校验。
* **真实诱骗原话 / 界面文案**：

> **【分步键盘引导弹窗（#floating-box）文案】**
> * `"Complete the task to proceed."`（英语：“完成任务以继续。”）
> * `"Step 1: Press Windows + R"`（英语：“第 1 步：按 Windows + R”）
> * `"Step 2: Press CTRL + V"`（英语：“第 2 步：按 CTRL + V”）
> * `"Step 3: Press ⏎ Enter"`（英语：“第 3 步：按 ⏎ Enter”）
> * `"Hint: use your keyboard"`（英语：“提示：请使用您的键盘”）

#### 阶段 4：公有云 OSS 载荷拉取与实测边界

* **行为序列与强迫交互**：
  1. 受害者在运行对话框粘贴回车后，隐藏窗口终端向 `storageinstance[.]oss-ap-southeast-1[.]aliyuncs[.]com` 请求 `pennicle[.]txt` 并在内存加载执行。
  2. 静态边界：本 `4,473` 字节单包 HTML 不含密码输入表单与 `LummaStealer` 家族明文字串，远端 `pennicle[.]txt` 载荷未包含在本地文件内，具体窃密行为依赖外部情报与父事件上下文关联。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **品牌热链与分段变量混淆架构**：页面直接热链第三方公共图标库渲染 hCaptcha 标识规避本地图像特征，并通过多段字符串变量拼接构造隐藏窗口解释器拉取命令，绕过静态单串匹配。
* **公有云白域托管架构**：二阶段文本载荷托管于 `aliyuncs[.]com` 公有云对象存储，借助高信誉白域规避网络出口拦截。
* **防御缓解要点**：在浏览器端识别非官方验证页触发 `clipboard.writeText` 后切换键盘指引弹窗的行为模式，并在终端侧拦截运行框拉起隐藏解释器访问公有云文本资源的执行链。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本案为基于本地 HTML 实样的静态逆向档案；关联母事件见同目录 `[事件] Lumma_Stealer假破解软件与Fake_CAPTCHA大面积窃密集群.md`）。
* **真实下载样本**：
  * MalwareBazaar 样本归档（SHA-256：`93e3d9f27acfa81dc9e186f36a92a4e07a0a464874b5131d1f71268f312215fe`）：[bazaar.abuse.ch/sample/93e3d9f27acfa81dc9e186f36a92a4e07a0a464874b5131d1f71268f312215fe/](https://bazaar.abuse.ch/sample/93e3d9f27acfa81dc9e186f36a92a4e07a0a464874b5131d1f71268f312215fe/)
  * 本地样本总库原始归档：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Web/malicious_samples/raw_archives/LummaStealer-hCaptcha-ClickFix_93e3d9f27acf_93e3d9f27acfa81dc9e186f36a92a4e07a0a464874b5131d1f71268f312215fe.zip`
  * 本地样本总库解包载荷：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Web/malicious_samples/payloads/LummaStealer-hCaptcha-ClickFix_93e3d9f27acfa81d.html`
