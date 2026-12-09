# [sample] 伪装发票双扩展名 `invoice.pdf.hta` 隐匿窗口拉取远程载荷执行案（`6ecbb803`）

* **攻击类型**：其他用户行为诱骗 · 双扩展名文件伪装与 Windows HTA 远程脚本加载器
* **活跃时间与地区**：2026 年 12 月 4 日捕获（MalwareBazaar 入库） · 未限定单一国家/地区（针对 Windows 桌面端用户） · 全明文 HTA 文件大小 `1,622` 字节，无内嵌二进制或页面视觉 UI
* **涉事软件与样本**：
  * **恶意家族与载体**：`HTA-InvoiceXMLHTTP` · 原始文件名 `invoice_mc3_976878e2cc.pdf.hta`（Windows HTML Application，声明应用名 `Document Viewer`，`<title>` 为空）
  * **远程载荷端点（已去活）**：`hxxp://171[.]22[.]133[.]62/9ac3b99c0b42da8832cd76ca90cd09f4f8dd6ecbc1168d36d247df5902396c6e/doc/invoice_mc3_976878e2cc[.]txt`
  * **完整 SHA-256**：`6ecbb803b0e6f6a27eeaf678bca9f6f299a7caa4881dfc64dfd57683ee6a5152`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/HTA-InvoiceXMLHTTP_6ecbb803b0e6_6ecbb803b0e6f6a27eeaf678bca9f6f299a7caa4881dfc64dfd57683ee6a5152.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/HTA-InvoiceXMLHTTP_6ecbb803b0e6f6a2.hta`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：`.pdf.hta` 双扩展名伪装诱导双击打开

* **行为序列与强迫交互**：
  1. 攻击者以发票文件常见命名 `invoice_mc3_976878e2cc.pdf.hta` 投递载体，利用 Windows 资源管理器默认隐藏已知扩展名的习惯，使末尾 `.hta` 被遮蔽并伪装为 `.pdf` 发票文档，诱导受害者双击打开。
  2. 载体内部仅 `1,622` 字节且零内嵌恶意二进制，页面未绘制任何可见提示文字或登录表单。
* **真实诱骗原话 / 界面文案**：

> **【文件名伪装诱饵】**
> * `"invoice_mc3_976878e2cc.pdf.hta"`（利用发票命名与 `.pdf.hta` 双扩展名伪装）

#### 阶段 2：最小化与屏外位移隐藏 `mshta.exe` 执行窗口

* **行为序列与强迫交互**：
  1. 双击后系统由 `mshta.exe` 宿主打开该文件；头部 `<HTA:APPLICATION>` 属性强制设置无边框、无标题栏、无系统菜单、隐藏任务栏图标且初始状态为最小化。
  2. 脚本加载瞬间将窗口尺寸缩为零并移出屏幕可视区外（`(-32000, -32000)`），避免弹出异常空白窗引起用户警觉或手动关闭。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（全程无可见界面）。

#### 阶段 3：远程拉取文本二阶段脚本与延迟定时调度边界

* **行为序列与强迫交互**：
  1. 隐藏窗口后，脚本依次尝试调用 `MSXML2.XMLHTTP.6.0` 与 `WinHttp.WinHttpRequest.5.1` COM 接口向裸 IP 端点发起同步 HTTP GET 请求，伪装常见浏览器 `User-Agent` 拉取二阶段文本文件 `invoice_mc3_976878e2cc.txt`。
  2. 若成功获取响应正文，则交由宿主脚本引擎以 `VBScript` 模式求值并依次触发预设入口函数（`UHkbQe`），同时设置 `90–300` 秒随机延迟调用（`FVRrtt`）与 `60` 秒周期轮询（`PIYXsV`）；若网络不可达则自动关闭窗口。
  3. **静态边界说明**：由于远程 `.txt` 二阶段载荷未随样本落盘，其具体落地行为与持久化逻辑超出静态分析可见范围。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **纯声明式无框隐藏壳配置**：样本通过 `<HTA:APPLICATION ID="app" APPLICATIONNAME="Document Viewer" BORDER="none" BORDERSTYLE="none" CAPTION="no" MAXIMIZEBUTTON="no" MINIMIZEBUTTON="no" SHOWINTASKBAR="no" SINGLEINSTANCE="yes" SYSMENU="no" WINDOWSTATE="minimize"/>` 剥离所有原生窗口标识，并配合窗口归零与屏外坐标实现视觉隐匿。
* **极薄无文件加载架构**：全文为可读文本（`printable_ratio=1.0`），内部无密码输入框或 HTML 视觉诱饵；欺骗面完全集中于文件命名与外部可执行宿主 `mshta.exe` 的映射关系，通过双通道 HTTP COM 客户端拉取裸 IP 文本脚本并结合随机延时与状态标志位（`ycStop` / `ycStaged`）控制执行节奏。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无（本篇基于本地捕获 HTA 实样全量静态分析整理）
* **真实下载样本**：
  * **完整 SHA-256**：`6ecbb803b0e6f6a27eeaf678bca9f6f299a7caa4881dfc64dfd57683ee6a5152`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/HTA-InvoiceXMLHTTP_6ecbb803b0e6_6ecbb803b0e6f6a27eeaf678bca9f6f299a7caa4881dfc64dfd57683ee6a5152.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/HTA-InvoiceXMLHTTP_6ecbb803b0e6f6a2.hta`
  * **关联本地历史归档路径**：`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\6ecbb803b0e6f6a2\6ecbb803b0e6f6a27eeaf678bca9f6f299a7caa4881dfc64dfd57683ee6a5152.hta`；`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\6ecbb803b0e6f6a27eeaf678bca9f6f299a7caa4881dfc64dfd57683ee6a5152.zip`（归档密码 `infected`）
