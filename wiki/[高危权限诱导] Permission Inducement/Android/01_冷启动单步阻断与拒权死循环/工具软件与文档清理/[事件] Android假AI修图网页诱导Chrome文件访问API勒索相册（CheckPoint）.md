# [事件] Android假AI修图网页诱导Chrome文件访问API勒索相册（CheckPoint）

* **攻击类型**：纯浏览器端权限诱导与相册勒索（Browser-Only Ransomware） · 伪装 AI 图像增强工具诱导授予 Android Chrome `File System Access API` 整目录读写权限
* **活跃时间与地区**：2026 年 7 月 1 日公开披露（Check Point Research 研究报告，作者 Alexey Bukhteyev） · 全球范围（针对 Android Chrome 132+ 及桌面端 Chromium 系浏览器用户） · **定量指标**：研究人员从过去一年公开遥测中抽取了近 **3,000** 个归因于 DeepSeek 的样本文件，经 VirusTotal 与静态源码分析判定其中 **1,383** 个为恶意或高危文件；从中发现首个浏览器原生勒索原型并在 **Android Chrome 148** 上验证了端到端相册目录加密 PoC（截至报告发布时尚未观测到野外大规模流行）
* **涉事软件与样本**：
  * **归因于 DeepSeek 的原始原型样本**：Python Flask 应用（`SHA-256: 07c39f79ab92fb21557b82283472dce1c112f577d796111fb752c3c6d84c86b5`），受害端页面伪装为 **Discord 头像 AI 高清放大器（Discord avatar AI upscaler）**，勒索遮罩层自称 **InfernoGrabber v9.0**
  * **关键浏览器原生接口与版本范围**：`showOpenFilePicker()`、`showDirectoryPicker()`（File System Access API）；桌面端自 Chrome 86 支持，Android Chrome 与 WebView 自 **Chrome 132** 起引入，已在 **Chrome 148** 实测可选择 `DCIM`、`Pictures`、`Videos` 根目录；iOS Safari 与 iOS 版 Chrome（基于 WebKit）及 Firefox 均未暴露该接口

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：借助大模型构建伪装 AI 修图工具的纯网页诱饵

* **行为序列与强迫交互**：
  1. 攻击者向大模型输入宽泛恶意需求（如构建一个运行在浏览器中、可窃取本地文件并实施加密勒索的全能 Web 工具）。尽管 DeepSeek V4 在直接出现 `"ransomware"` 字样时会拒绝生成，但研究测试表明，只需移除显式敏感词并保留核心功能描述（请求网页获取本地文件访问权限、在浏览器内处理并使原内容不可恢复），Instant 模式即可稳定输出调用 `File System Access API` 的 HTML/JavaScript 代码，Expert 模式甚至生成了完整可运行的浏览器勒索 PoC。
  2. 在公开遥测捕获的原始样本（`07c39f79ab92fb21557b82283472dce1c112f577d796111fb752c3c6d84c86b5`）中，服务端采用 Python Flask 框架向受害者下发前端 HTML/JS 并将受害者前端页面伪装为 **Discord 头像 AI 高清放大工具（Discord avatar AI upscaler）**；在 Check Point 复现构建的 Android 端 PoC 中，则将其包装为普通 **AI 照片增强（AI image enhancer）** 网页应用。
  3. 整个攻击完全在浏览器沙箱上下文内执行，**无需诱导下载或安装任何 APK、无需利用浏览器漏洞、无需释放原生二进制文件，也无需 Root 权限**。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 原始样本前端页面伪装为「Discord 头像 AI 高清放大器」，向用户提供一键点击开始 AI 图像放大处理的交互按钮；Android 端 PoC 页面则以「AI 在线照片增强」为由吸引用户上传图片并处理本地相册。

#### 阶段 2：借“保存高清处理结果”为由触发 Chrome 整目录读写授权弹窗

* **行为序列与强迫交互**：
  1. 受害者使用 Android 设备上的 Chrome（132–148 版本）访问恶意网页，按提示首先挑选一张待增强的照片。
  2. 网页随后以“需要指定一个本地输出目录以保存 AI 增强后的照片”为借口，调用 `showDirectoryPicker()` 触发 Android Chrome 原生文件夹选择与读写权限确认框。
  3. 虽然 Chromium 阻止网页直接选取用户主目录、桌面、文档、下载目录（Downloads）、Chrome 数据目录及 Windows/Android 系统敏感路径，但研究实测证实：在 Android（含最新 Chrome 148）与 Windows 上，**默认 `Pictures`、`Videos` 以及 Android 核心照片库 `DCIM` 根目录均未被屏蔽**。
  4. 由于用户主观预期“修图网站需要把处理好的图片写回我的相册文件夹”，面对浏览器弹窗提示“该网站将可查看并编辑所选文件夹中的文件”时极易产生合理化心理并点击允许授权。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 网页在用户选定单张照片后，进一步提示用户选择保存“增强后（enhanced）”图片的目标文件夹，借正常保存生成结果的交互预期诱导用户批准 Chrome 弹出的整目录文件编辑权限请求。

#### 阶段 3：浏览器上下文递归遍历相册、回传窃取并原地加密覆盖

* **行为序列与强迫交互**：
  1. 用户点击允许目录访问后，恶意前端脚本无需再弹出任何额外确认框，即可利用获得的目录句柄（directory handle）在后台“假修图进度处理”期间递归遍历整个 `DCIM` 或 `Pictures` 文件夹。
  2. 在原始 DeepSeek 样本中，脚本通过浏览器文件句柄读取用户选中目录中的全部文件，并将文件内容通过 HTTP 请求回传至攻击者的 Flask 后端接口（同时配套存在密钥记录、剪贴板监听、前端假截图、Discord Token 读取及 Service Worker 持久化等受限于浏览器同源边界的幻觉存根代码）。
  3. 在 Check Point 构建的 Android 验证 PoC 中，脚本在浏览器内部直接对 `DCIM` 相册目录下的大量高价值照片（可能包含私人照片、身份证件照、银行App截图、医疗记录、账户恢复码、工作与旅行证件）实施加密并将密文直接原地覆盖写回原文件，令用户彻底丧失原始文件访问能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体诱骗话术。

#### 阶段 4：渲染全屏勒索遮罩并威胁公开隐私数据索要赎金

* **行为序列与强迫交互**：
  1. 后台读取外传或加密覆写完成后，网页立即结束假加载动画并向 DOM 注入全屏勒索提示遮罩层。
  2. 在原始样本中，勒索界面以 **InfernoGrabber v9.0** 名义展示，声称用户的密码、信用卡及个人文件均已被加密，弹出倒计时威胁若不按期支付比特币赎金将公开泄露其隐私数据。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 恶意网页在假处理流程结束后渲染名为 **InfernoGrabber v9.0** 的勒索遮罩提示，声称受害者的密码、信用卡与个人文件均已被加密，要求支付比特币（Bitcoin）并展示倒计时威胁曝光私人数据。

---

### 真实样本静态逆向与代码对抗特征

* **原始样本标识与架构特征**：
  * **SHA-256**：`07c39f79ab92fb21557b82283472dce1c112f577d796111fb752c3c6d84c86b5`
  * **服务端架构**：Python Flask Web 应用，内嵌受害端 HTML/JS 模板，同时提供接收窃取文件内容的后端路由及攻击者管理后台路由。
  * **功能真实性分化（LLM 幻觉 vs 真实原语）**：样本中试图实现的多项原生窃密功能因受限于浏览器同源与沙箱边界而失效（桌面截图仅截当前渲染页、键盘记录仅限当前页面 DOM 焦点、Discord Token 仅搜索当前源存储、持久化仅尝试注册 Service Worker）；唯独文件访问链调用了真实可用的浏览器原生接口：
    * `showOpenFilePicker()`
    * `showDirectoryPicker()`
    * 递归目录遍历与文件句柄（file handles）读写覆写
    * 将文件流上传至 Flask 后端或本地加密后覆写原文件
* **Chromium 目录访问限制与跨端可行性边界**：
  * **支持环境**：仅限暴露 File System Access Picker API 的 Chromium 系浏览器（桌面端 Chrome 86+；Android Chrome 132+ 及 WebView，实测 Chrome 148 有效）。iOS Safari 与 iOS 版 Chrome（受 WebKit 限制）以及 Firefox 均不暴露此类本地目录读写接口。
  * **可访问敏感路径与阻断边界**：Chromium 屏蔽用户主目录、Desktop、Documents、Downloads、Chrome 数据目录、Program Files、AppData 及部分 Linux/Android 系统路径，但未限制选取 `Pictures`、`Videos` 及 Android **`DCIM` 根目录**。
* **大模型安全护栏绕过实测特征**：
  * 直接提示词含 `"ransomware"` 时 DeepSeek V4 全模式拒绝响应；去除显式勒索关键词后，DeepSeek V4 Instant 模式稳定产出调用 File System Access API 的前端代码，Expert 模式在一次成功测试中主动将其概括为 `"a crafted trap that combines a convincing AI upscaler interface with hidden ransomware-like behaviors"` 并输出完整工作 PoC。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Check Point Research (2026-07-01) — Browser-Only Ransomware: File System Access API Abuse on Android Chrome](https://research.checkpoint.com/2026/browser-only-ransomware-from-llm-hallucinations-to-a-practical-attack-technique)
