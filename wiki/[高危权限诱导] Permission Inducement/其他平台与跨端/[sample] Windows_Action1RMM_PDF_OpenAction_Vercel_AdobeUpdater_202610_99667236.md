# [sample] Windows Action1 RMM（99667236）仿交易回单 PDF 内嵌假 Adobe 更新弹窗与 Vercel 托管投递样本剖析

* **攻击类型**：高危权限诱导 · 伪装交易回单 PDF 文档点击链接诱导下载假更新程序并滥用商业 RMM（`Action1`）
* **活跃时间与地区**：首次捕获日期 `2026-10-19`（来源：MalwareBazaar 在野样本）· 文档采用英文财务发票/交易回单模板，具体受害地区与发案规模未在单包档案中披露
* **涉事软件与样本**：伪装交付文件 `Transaction_receipt.pdf`（`200,249` 字节，`%PDF-1.3`）；假冒 `Adobe Flash Reader` 更新提示窗口；云托管下载链接 `hxxps://user-iota-lake[.]vercel[.]app/adobe_updaters[.]zip`；关联滥用商业 RMM 家族 `Action1RMM-Abuse`（情报归因下一阶段加载正版签名 `Action1` RMM 代理）；SHA-256 `996672367ea46d6a367ba0329f7d62cb761ba860f2f482651c65d9ef84a10863`（本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Windows/malicious_samples/raw_archives/Action1RMM-Abuse_996672367ea4_996672367ea46d6a367ba0329f7d62cb761ba860f2f482651c65d9ef84a10863.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Windows/malicious_samples/payloads/Action1RMM-Abuse_996672367ea46d6a.pdf`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿交易回单 PDF 投递与假 Adobe Flash 更新遮罩诱导

* **行为序列与强迫交互**：
  1. 攻击者通过财务往来或交易通知邮件投递名为 `Transaction_receipt.pdf`（`200,249` 字节）的纯文档诱饵；由于该 PDF 不含本地可执行体或 Office 宏代码，能够直接绕过传统邮件网关的静态恶意代码查杀。
  2. 受害者打开 PDF 后，页面主体呈现一张经高斯模糊处理的商业发票/银行汇款对账单背景（可见模糊的 Invoice 抬头、日期、金额与银行账号栏目），正中央覆盖一个黑色高对比度模态提示框。
  3. 提示框左上角嵌入红色 `Adobe` 标志，声称必须先更新“Adobe Flash Reader”才能查看该 PDF 文档，并在右下角放置显著的 `DOWNLOAD` 按钮诱导点击。
* **真实诱骗原话 / 界面文案**：

> **【样本 PDF 页面实提假更新弹窗文案】**
> * `"An updater to adobe flash reader is needed to view this pdf, download the latest adobe flash now."`（需要 Adobe Flash Reader 更新程序才能查看此 PDF，请立即下载最新版 Adobe Flash。）
> * `"DOWNLOAD"`（下载）

![阶段 1 实景（样本实提）：SHA-256 996672367ea4 样本 PDF 首页真实画面（模糊的商业发票与银行汇款单背景上方覆盖黑色伪造 Adobe 更新弹窗，左上角含红色 Adobe 图标，白色提示语要求下载更新 Adobe Flash Reader 以查看 PDF，右下角设有 DOWNLOAD 按钮）](../../assets/samples/windows/996672367ea4_pdf_lure_page1.png)

#### 阶段 2：PDF `/S /URI` 动作跳转白域 Vercel 拉取伪装更新包

* **行为序列与强迫交互**：
  1. 受害者点击 PDF 中的 `DOWNLOAD` 按钮后，触发文档内嵌的 `/S /URI` 外部跳转动作，直接访问托管在无服务器云平台 Vercel 上的高信誉域名路径 `hxxps://user-iota-lake[.]vercel[.]app/adobe_updaters[.]zip`。
  2. 浏览器从 `vercel.app` 合法主域下载名为 `adobe_updaters.zip` 的压缩归档，借助白域云托管规避企业网络与浏览器对陌生恶意域名的拦截。
* **真实诱骗原话 / 界面文案**：原文未披露 Vercel 下载着陆页具体 HTML 文案（PDF 内仅见 `/S /URI` 目标下载链接）。

#### 阶段 3：诱导解压执行并点击放行 UAC 系统授权

* **行为序列与强迫交互**：
  1. 受害者解压 `adobe_updaters.zip` 并运行伪装成 Adobe 更新组件的安装程序。
  2. 根据情报关联归因，后续载荷实际投放携带商业合法签名的 `Action1` 远控客户端安装器；系统弹出 Windows UAC 管理员权限确认框时，受害者误以为正在安装合法的 PDF 阅读组件更新而点击「Yes」予以放行。
* **真实诱骗原话 / 界面文案**：PDF 样本本身不含后续安装器字节；携带合法发布者签名的更新/安装程序触发 Windows 11 安全桌面 UAC 确认框的同序列交互形态如下参照图所示。

![阶段 3 实景（机制参照）：Windows 11 安全桌面签名安装器 UAC 提权确认窗（图中展示伪装情景下合法签名 Adobe 安装器触发的 User Account Control 弹窗，显示 Verified publisher 与管理员确认及 Yes / No 按钮，用于参照受害者误信“更新阅读器”而在 UAC 阶段点击放行的关键交互节点）](../../assets/samples/windows/ref_official_win11_uac_signed_adobe_cred.png)

#### 阶段 4：Action1 云端远控驻留与终端全面接管（链上机制参照）

* **行为序列与强迫交互**：
  1. 安装完成后，`Action1` 商业 RMM 代理在后台以系统级权限常驻运行，免去攻击者自建 C2 服务器而直接通过 Action1 官方云端控制面板上线。
  2. 攻击者随即获得受害主机的远程屏幕操控、文件窃取与远程脚本执行能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 4 实景（机制参照）：商业 RMM 远程运维接管控制台机制参照（图中为 SimpleHelp 技师端控制台实景，展示主机上线后的设备分组、会话详情、实时屏幕缩略图与远程工具栏，用于参照受害者放行预配置商业 RMM 后攻击者端实现全面接管的效果，非 Action1 专属控制面板）](../../assets/samples/windows/official_rmm_simplehelp_ui.png)

---

### 真实样本静态逆向与代码对抗特征

* **PDF 容器与格式特征**：
  * 本地实样 `996672367ea46d6a367ba0329f7d62cb761ba860f2f482651c65d9ef84a10863.pdf` 文件头为 `%PDF-1.3`，实测大小 `200,249` 字节。
* **文档内嵌动作与外部载荷边界**：
  * PDF 字节内实测存在明文 `/S /URI` 动作字典，直接指向 `hxxps://user-iota-lake[.]vercel[.]app/adobe_updaters[.]zip`。
  * 经本地字节核验，样本自身仅包含 `/S /URI` 交互跳转动作，未在文件字节中检出 `/OpenAction` 自动触发键，亦未在 PDF 内部直接嵌入 `Action1` RMM 可执行二进制（商业 RMM 载荷属于沿 `vercel.app` 链接下载 `adobe_updaters.zip` 后的第二阶段投递物）。
* **视觉与结构对抗特征**：
  * 渲染层利用“模糊高可信财务发票底图 + 黑底假冒 Adobe Flash 过期提示框 + 高亮 DOWNLOAD 按钮”制造急迫感，诱使用户主动触发 `/S /URI` 外跳下载，规避了传统 PDF 内嵌恶意 JS 或可执行对象导致的邮件网关拦截。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇为 MalwareBazaar 在野样本单包实测逆向归档）
* **真实下载样本**：
  * MalwareBazaar 样本检索（SHA-256：`996672367ea46d6a367ba0329f7d62cb761ba860f2f482651c65d9ef84a10863`）：[bazaar.abuse.ch/sample/996672367ea46d6a367ba0329f7d62cb761ba860f2f482651c65d9ef84a10863/](https://bazaar.abuse.ch/sample/996672367ea46d6a367ba0329f7d62cb761ba860f2f482651c65d9ef84a10863/)
  * 样本总库归档（原始加密归档）：[Action1RMM-Abuse_996672367ea4_996672367ea46d6a367ba0329f7d62cb761ba860f2f482651c65d9ef84a10863.zip](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Windows/malicious_samples/raw_archives/Action1RMM-Abuse_996672367ea4_996672367ea46d6a367ba0329f7d62cb761ba860f2f482651c65d9ef84a10863.zip)
  * 样本总库归档（解包载荷）：[Action1RMM-Abuse_996672367ea46d6a.pdf](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Windows/malicious_samples/payloads/Action1RMM-Abuse_996672367ea46d6a.pdf)
  * 调研语料本地路径：[996672367ea46d6a367ba0329f7d62cb761ba860f2f482651c65d9ef84a10863.pdf](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/996672367ea46d6a/996672367ea46d6a367ba0329f7d62cb761ba860f2f482651c65d9ef84a10863.pdf)
