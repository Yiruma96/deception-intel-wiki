# [sample] ClickFix_reCAPTCHA_AlibabaCloud_OSS_Payload_1882cd2a（2024-11 仿 Google reCAPTCHA 滥用阿里云 OSS 托管载荷实样）

* **攻击类型**：ClickFix 命令诱导与公有云白域滥用 · 仿冒 Google reCAPTCHA 弹窗诱导剪贴板注入与远程内存执行
* **活跃时间与地区**：2024-11-07 首次捕获（`live_malwarebazaar`） · 面向 Windows 桌面浏览器用户；原档案未披露具体受害国家、感染量与涉案金额
* **涉事软件与样本**：
  * **诱饵样本与仿冒品牌**：`j0mvnOAe.htm`（体积 `3,991` 字节）；仿冒 `Google reCAPTCHA v2` 校验框（直接热链官方图标 `hxxps://www[.]gstatic[.]com/recaptcha/api2/logo_48[.]png` 与 `cdnjs[.]cloudflare[.]com` 样式表）
  * **恶意家族**：`reCAPTCHA-ClickFix-AliOSS`
  * **公有云托管端点（已去活）**：阿里云新加坡对象存储桶 `hxxps://zip-store[.]oss-ap-southeast-1[.]aliyuncs[.]com/v2-sep-baba[.]txt`
  * **SHA-256**：`1882cd2a1c88983baf56c539f4957d36aae7f27d5339df7e97c03c807ce2cb79`
  * **本地样本总库路径**：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Web/malicious_samples/raw_archives/reCAPTCHA-ClickFix-AliOSS_1882cd2a1c88_1882cd2a1c88983baf56c539f4957d36aae7f27d5339df7e97c03c807ce2cb79.zip`；`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Web/malicious_samples/payloads/reCAPTCHA-ClickFix-AliOSS_1882cd2a1c88983b.htm`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒 Google reCAPTCHA v2 校验卡片展示

* **行为序列与强迫交互**：
  1. 用户访问仅 `3,991` 字节的钓鱼页面 `j0mvnOAe.htm`，页面通过热链 Google 官方 `gstatic.com` 图标渲染高仿 `reCAPTCHA v2` 验证卡片，并附带隐私政策与服务条款样式页脚。
* **真实诱骗原话 / 界面文案**：

> **【仿 Google reCAPTCHA 卡片界面文案】**
> * `"reCAPTCHA Verification"` / `"reCAPTCHA v2"`（英语，标题与卡片抬头：“reCAPTCHA 验证” / “reCAPTCHA v2”）
> * `"Please verify that you're not a robot by checking the box below."`（英语，提示语：“请勾选下方选框以验证您不是机器人。”）
> * `"I'm not a robot"`（英语，按钮文案：“我不是机器人”）
> * `"This site is protected by reCAPTCHA and the Google Privacy Policy and Terms of Service apply."`（英语，底部仿冒声明：“本网站受 reCAPTCHA 保护，适用 Google 隐私政策和服务条款。”）

#### 阶段 2：点击复选框静默写入剪贴板并置暗背景叠层

* **行为序列与强迫交互**：
  1. 用户点击 `#verifyButton` 后，内联脚本动态创建隐藏 `<textarea>` 元素并调用 `document.execCommand('copy')`，将指向阿里云新加坡 OSS 文本资源的隐藏窗口 PowerShell 拉取指令写入剪贴板。
  2. 同步为原卡片容器添加 `.dimmed` 透明降暗样式并激活全屏遮罩 `#overlay`，突出居中浮出的操作步骤弹窗 `#recaptchaPopup` 强迫用户按步骤交互。
* **真实诱骗原话 / 界面文案**：

> **【变暗遮罩弹窗强制指引文案】**
> * `"Verification Steps"`（英语，弹窗标题：“验证步骤”）
> * `"1. Press Windows Button + R"`（英语：“1. 按下 Windows 键 + R”）
> * `"2. Press CTRL + V"`（英语：“2. 按下 CTRL + V”）
> * `"3. Press Enter"`（英语：“3. 按下 Enter 键”）

#### 阶段 3：诱导调用运行框并从阿里云 OSS 拉取脚本

* **行为序列与强迫交互**：
  1. 受害者依步骤在 `Win + R` 运行框粘贴回车后，触发隐藏窗口模式的 `powershell.exe`，向公有云白域 `zip-store[.]oss-ap-southeast-1[.]aliyuncs[.]com` 请求 `v2-sep-baba[.]txt` 并尝试在内存中解析执行其返回内容。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（执行在系统运行框与后台 PowerShell 中进行）。

#### 阶段 4：远端二阶段载荷边界

* **行为序列与强迫交互**：
  1. 阿里云 OSS 桶上的远端文本 `v2-sep-baba[.]txt` 未包含在当前 `3,991` 字节单包 HTML 样本中，后续具体远控或窃密功能取决于该文本载荷运行期的下发内容。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **热链官方资产与 DOM 遮罩视觉压迫**：页面直接引用 Google `gstatic.com` 官方图标规避自建图片特征，并在点击事件后通过 `.dimmed` 与半透明遮罩压低背景权重，引导视觉焦点集中至分步快捷键指示框。
* **公有云白域托管与剪贴板投毒架构**：攻击者借助隐藏 `<textarea>` 与 `document.execCommand('copy')` 将远程脚本拉取逻辑（依托合法的 `aliyuncs[.]com` 域名信誉托管二阶段文本载荷）注入剪贴板；防御侧应结合非官方域渲染 reCAPTCHA 视觉模板、脚本自动写入含云存储/解释器语义文本到剪贴板及 `Win + R` 关联 PowerShell 外连行为进行联合阻断。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本案为基于本地落地网页实样的静态逆向档案；关联背景可参见 `wiki/[ClickFix命令诱导] ClickFix Inducement/[事件] ClearFake仿Google reCAPTCHA人机校验弹窗分步图文诱开终端粘贴命令.md`）。
* **真实下载样本**：
  * **来源池**：`live_malwarebazaar`（家族分类：`reCAPTCHA-ClickFix-AliOSS`；原始文件名 `j0mvnOAe.htm`）
  * **SHA-256**：`1882cd2a1c88983baf56c539f4957d36aae7f27d5339df7e97c03c807ce2cb79`
  * **本地样本总库路径**：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Web/malicious_samples/raw_archives/reCAPTCHA-ClickFix-AliOSS_1882cd2a1c88_1882cd2a1c88983baf56c539f4957d36aae7f27d5339df7e97c03c807ce2cb79.zip`；`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Web/malicious_samples/payloads/reCAPTCHA-ClickFix-AliOSS_1882cd2a1c88983b.htm`
