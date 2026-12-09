# [sample] 高仿 `ShareFile 2026.4` 安全文档门户 HTA 协同进度条诱导 UAC 安装恶意 MSI 案（`236a5409`）

* **攻击类型**：其他用户行为诱骗 · 商业文档门户伪装与系统 UAC 提权诱导执行（`HTA-ShareFileUAC` 家族）
* **活跃时间与地区**：2026 年 11 月 28 日捕获（MalwareBazaar 入库） · 面向企业办公文档用户（全英文界面仿冒 `ShareFile Secure Document Portal · 2026.4`） · 明文 HTA 文件大小 `46,004` 字节（未披露具体感染规模与涉案金额）
* **涉事软件与样本**：
  * **恶意家族与载体**：`HTA-ShareFileUAC` · 载体名 `Documents_en028.hta`（窗口标题 `ShareFile Document Retrieval`，HTA 应用名 `ShareFileRetriever`，不含密码输入表单）
  * **远程载荷端点（已去活，由十六进制下标数组还原）**：`hxxps://dl[.]cyclenetixsecure[.]com/api/build/a05c3493-7bb1-40a7-8187-f9157aa38d12/download`
  * **本地落地安装包路径**：`%LOCALAPPDATA%\ShareFile\WorkspaceAgent_NRX2UY.msi`
  * **完整 SHA-256**：`236a5409a4b4d5a8cb2a4994cc673a2b3462e27388b4681c16b0277137b3fece`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/HTA-ShareFileUAC_236a5409a4b4_236a5409a4b4d5a8cb2a4994cc673a2b3462e27388b4681c16b0277137b3fece.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/HTA-ShareFileUAC_236a5409a4b4d5a8.hta`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：高仿 `ShareFile` 安全文档门户界面构建信任

* **行为序列与强迫交互**：
  1. 受害者打开伪装文档附件 `Documents_en028.hta` 后，`mshta.exe` 呈现 `640×440` 像素居中窗口，禁用右键菜单与文本选择，并移除系统菜单以防止轻易切换或查看源码。
  2. 界面高度还原 `ShareFile` 紫蓝配色（`#6262EF`）、SVG 文档图标与版本号 `Secure Document Portal · 2026.4`，以“加密文档正在准备与检索”为由要求用户不要关闭窗口。
* **真实诱骗原话 / 界面文案**：

> **【高仿 ShareFile 门户初始界面文案（英文原文）】**
> * 窗口与品牌栏：`"ShareFile Document Retrieval"` / `"ShareFile"` / `"Secure Document Portal · 2026.4"`（英文：“ShareFile 文档检索” / “ShareFile 安全文档门户 · 2026.4”）
> * 主提示与状态：`"Please wait while we retrieve your documents"` / `"Connecting to secure ShareFile servers…"`（英文：“请稍候，我们正在检索您的文档” / “正在连接安全 ShareFile 服务器……”）
> * 信息卡片：`"Secure Retrieval"` — `"Your encrypted document is being prepared. Please do not close this window."`（英文：“安全检索 — 您的加密文档正在准备中，请勿关闭此窗口。”）
> * 底部说明与按钮：`"This usually only takes a few minutes."` / `"ShareFile keeps your documents secure."` / `"Cancel"`（英文：“这通常只需几分钟。” / “ShareFile 保护您的文档安全。” / “取消”）

#### 阶段 2：后台多通道拉取 MSI 安装包与动态进度条安抚

* **行为序列与强迫交互**：
  1. 页面加载 `2.2` 秒（`PREP_MS = 2200`）后开始推进进度条并轮询安装状态；当直接远程安装通道受阻时，脚本依次通过 XHR、WinHTTP 与临时脚本下载回退机制向 `dl[.]cyclenetixsecure[.]com` 拉取 `WorkspaceAgent_NRX2UY.msi` 并写入 `%LOCALAPPDATA%\ShareFile\`。
  2. 下载完成前校验文件大小与 OLE2/MSI 文件头魔数（`0xD0 0xCF 0x11 0xE0`），同时界面持续轮播“正在检索加密文件 / 解密文档 / 安装 ShareFile 查看器”状态文本以维持可信感。
* **真实诱骗原话 / 界面文案**：

> **【下载与安装阶段进度条轮播状态（`_0xAE61[0x6..0xa]`）】**
> * `"Retrieving encrypted file..."`（英文：“正在检索加密文件...”）
> * `"Decrypting document..."`（英文：“正在解密文档...”）
> * `"Installing ShareFile Viewer..."`（英文：“正在安装 ShareFile 查看器...”）
> * `"Applying updates..."`（英文：“正在应用更新...”）
> * `"Finalizing..."`（英文：“正在完成...”）

#### 阶段 3：进度卡点协同触发系统 UAC 提权诱导授权安装

* **行为序列与强迫交互**：
  1. 载荷准备就绪后，脚本借管理员提权方式调用 `msiexec.exe` 静默安装 `WorkspaceAgent_NRX2UY.msi`，并设置 `UAC_TIMEOUT_MS = 150000`（150 秒）等待用户操作，诱导受害者将系统弹出的 UAC 提权框误认为文档查看器或解密组件的正常授权步骤并点击“是”。
  2. 若用户拒绝提权或安装成功，页面相应切换为“需要管理员批准”错误提醒或“ShareFile 查看器安装完成”安抚结束页。
* **真实诱骗原话 / 界面文案**：

> **【提权拒绝提示与安装完成安抚文案（`_0xAE61`）】**
> * `"Administrator approval is required"`（英文：“需要管理员批准”）
> * `"Please check your internet connection and try again."` / `"Get the installer from sharefile.com"`（英文：“请检查网络连接并重试。” / “从 sharefile.com 获取安装程序”）
> * `"Installation complete!"` / `"ShareFile Viewer is now installed"` / `"The viewer will be available the next time you open a secure document."` / `"You can now close this window."`（英文：“安装完成！” / “ShareFile 查看器现已安装” / “下次打开安全文档时即可使用该查看器。” / “您现在可以关闭此窗口。”）

---

### 真实样本静态逆向与代码对抗特征

* **商业化生成套件遗留痕迹**：源码脚本头部保留明文模板注释 `// CHANGE THIS URL MANUALLY`，核心配置集中于 `MSI_URL`、`PREP_MS`（`2200`）、`UAC_TIMEOUT_MS`（`150000`）、`INSTALL_MAX_MS`（`300000`）、`INSTALL_STALL_MS`（`60000`）与 `EXPECT_BYTES`（`15000000`）等可配置参数，呈现模块化商品套件特征。
* **十六进制下标混淆与静态边界**：脚本内所有 URL、错误文案及辅助下载文本（`PS_PS`）均编码存入全局数组 `_0xAE61`，通过十六进制索引动态引用；文件头声明 `<hta:application applicationname="ShareFileRetriever" border="thin" caption="yes" sysmenu="no" contextmenu="no" selection="no" singleinstance="yes" />`，无密码框控件，最终远端 MSI 载荷的具体恶意功能需获取二阶段样本后进一步核实。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无（本篇基于本地捕获 HTA 实样全量源码逆向整理）
* **真实下载样本**：
  * **完整 SHA-256**：`236a5409a4b4d5a8cb2a4994cc673a2b3462e27388b4681c16b0277137b3fece`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/HTA-ShareFileUAC_236a5409a4b4_236a5409a4b4d5a8cb2a4994cc673a2b3462e27388b4681c16b0277137b3fece.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/HTA-ShareFileUAC_236a5409a4b4d5a8.hta`
  * **关联本地历史归档路径**：`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\236a5409a4b4d5a8\236a5409a4b4d5a8cb2a4994cc673a2b3462e27388b4681c16b0277137b3fece.hta`；`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\236a5409a4b4d5a8cb2a4994cc673a2b3462e27388b4681c16b0277137b3fece.zip`（归档密码 `infected`）
