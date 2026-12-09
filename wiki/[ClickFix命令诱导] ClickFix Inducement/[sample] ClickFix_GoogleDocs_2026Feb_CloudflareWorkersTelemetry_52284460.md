# [sample] ClickFix_GoogleDocs_2026Feb_CloudflareWorkersTelemetry_52284460（仿 Google Docs 供应商文档与 Serverless 遥测 ClickFix 实样）

* **攻击类型**：ClickFix 命令诱导 / B2B 虚假文档解锁欺诈 / Serverless 恶意托管
* **活跃时间与地区**：2026-02-28 首次捕获 · 瞄准哥伦比亚企业及西班牙语 B2B 供应链文档场景（正文涉及哥伦比亚供应商 `Servifetec SAS` 与 2026 年 2 月函件）；单包独立静态样本（47,719 字节）
* **涉事软件与样本**：仿冒平台 Google Docs；文档伪装主体 `Servifetec SAS`（致 `Drummondltd` 认证供应商更新档案）；恶意家族 `ClickFix-GoogleDocs-Workers`；Cloudflare Workers 载荷端点 `hxxps://google-securedocs[.]makeneg458[.]workers[.]dev/s?id=l69l06y0`；遥测与状态接口 `/api/stats/beacon`、`/api/stats/copy-event`、`/api/status?id=`；SHA-256 `5228446007c92989151fbb027e6d887c4c985e4524d6e8c065488095c896e6d3`；本地归档 `样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Web/malicious_samples/raw_archives/ClickFix-GoogleDocs-Workers_5228446007c9_5228446007c92989151fbb027e6d887c4c985e4524d6e8c065488095c896e6d3.zip` 与解包载荷 `样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Web/malicious_samples/payloads/ClickFix-GoogleDocs-Workers_5228446007c92989.htm`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：高仿 Google Docs 模糊文档与端指纹采集

* **行为序列与强迫交互**：
  1. 受害者打开高度仿冒 Google Docs 工具栏与菜单的网页后，主文档区呈模糊锁定状态。
  2. 页面加载同时自动向 `/api/stats/beacon` 上报 `link_id`、屏幕分辨率、操作系统平台与时区指纹，并开始持续轮询状态接口等待解锁。
* **真实诱骗原话 / 界面文案**：

> **【仿冒 B2B 供应商文档正文】**
> * "Documentación Servifetec SAS - Actualización Proveedor 2025"（Servifetec SAS 文档 - 2025 供应商更新）
> * "En atención a su comunicación del 4 de febrero de 2026 y como seguimiento al envío de certificados, presentamos la documentación completa de Servifetec SAS para la actualización de nuestro registro como proveedor certificado de Drummondltd."（遵照贵司 2026 年 2 月 4 日函件并作为证书提交跟进，兹呈报 Servifetec SAS 完整资料以更新 Drummondltd 认证供应商名录。）

#### 阶段 2：组织安全证书安装诱导与双路径剪贴板写入

* **行为序列与强迫交互**：
  1. 前台覆盖全屏弹窗，谎称需安装组织安全证书方可访问受保护文档，隐藏实际命令为“加密安装指令”。
  2. 用户点击“复制到剪贴板”按钮后，页面通过现代剪贴板 API 与离屏文本域回退机制写入混淆后的终端指令，并向 `/api/stats/copy-event` 上报转化事件。
* **真实诱骗原话 / 界面文案**：

> **【假组织安全证书弹窗】**
> * "Security verification required / To access this document, please install your organization's security certificate"（需要安全验证 / 要访问此文档，请安装贵组织的安全证书）
> * "This is a standard security procedure for protected documents. The certificate only needs to be installed once."（这是受保护文档的标准安全流程，证书仅需安装一次。）
> * "Security Certificate Installer / Official certificate from your organization / Encrypted installation command"（安全证书安装器 / 来自贵组织的官方证书 / 加密安装命令）
> * "Copy to clipboard" / "Copied!"（复制到剪贴板 / 已复制！）

#### 阶段 3：内嵌六步交互式桌面动画教程诱导执行

* **行为序列与强迫交互**：
  1. 弹窗内部嵌入无限循环播放的模拟 Windows 桌面教学动画，演示点击复制、按下 `Win + R`、`Ctrl + V` 粘贴确认，以及 10 秒倒计时后文档自动解锁的视觉反馈。
* **真实诱骗原话 / 界面文案**：

> **【模拟安装教程与等待提示】**
> * "Waiting for verification... Please wait ~10 seconds after running the command"（等待验证……运行命令后请等待约 10 秒）
> * "Certificate installed successfully!" / "sec to unlock document" / "Unlocked!"（证书安装成功！ / 秒后解锁文档 / 已解锁！）

#### 阶段 4：Workers 边缘域远端内存执行与前端状态解锁

* **行为序列与强迫交互**：
  1. 受害者在本地运行混淆脚本指令后，终端从 Cloudflare Workers 托管地址拉取后续代码在内存中执行。
  2. 后台回传执行状态后，前端状态轮询接口收到解锁标志并移除遮罩，展示明文供应商文档以完成欺骗闭环。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Serverless 边缘云托管与字符拼接混淆**：第二阶段载荷托管于 Cloudflare `workers.dev` 域以借助高信誉边缘基础设施规避传统域名黑名单（实样不含密码输入框）；指令层通过字符码拼接重构执行原语，降低静态明文关键词识别率。
* **运营级遥测埋点与状态联动闭环**：内置环境指纹信标接口与复制转化统计端点，并利用短周期状态轮询实现执行后自动去模糊解锁文档，提升受骗用户的可信度感知。
* **交互动画心理锚定**：通过模拟桌面窗口、光标轨迹及倒计时解锁动效大幅降低技术操作门槛与心理戒备。
* **防御缓解要点**：加强对 `*.workers.dev` 等 Serverless 域名用于分发非预期脚本流量的出站监控，在终端侧拦截假借“文档解锁/证书安装”页面的剪贴板投毒与 `Win + R` 联动执行。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本篇为基于本地实样直接逆向重构的独立样本档案，无新增外部权威网页报道；关联主事件档案：[[[事件] Recorded Future披露ClickFix五簇行动仿冒QuickBooks财会与房产法务跨端诱导运行命令]]
* **真实下载样本**：
  * 样本来源池：`MalwareBazaar_Live_2026`（SHA-256：`5228446007c92989151fbb027e6d887c4c985e4524d6e8c065488095c896e6d3`）
  * 本地压缩归档：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Web/malicious_samples/raw_archives/ClickFix-GoogleDocs-Workers_5228446007c9_5228446007c92989151fbb027e6d887c4c985e4524d6e8c065488095c896e6d3.zip`
  * 本地解包载荷：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Web/malicious_samples/payloads/ClickFix-GoogleDocs-Workers_5228446007c92989.htm`
