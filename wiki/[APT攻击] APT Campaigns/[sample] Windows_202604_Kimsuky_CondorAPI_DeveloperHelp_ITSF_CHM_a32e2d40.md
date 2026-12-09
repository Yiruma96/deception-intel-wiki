# [sample] 朝鲜 Kimsuky 面向开发者的伪造 API 帮助文档 Condor_API-1.chm（16.3 KB ITSF 编译帮助载体，与同期 api_reference.chm 形成研发鱼叉系列实样）

* **攻击类型**：APT 定向鱼叉投递 · 伪造开发者 SDK/API 技术帮助文档（`.chm` 编译 HTML 帮助载体）诱骗双击触发 `hh.exe` 与隐藏 `Shortcut` ActiveX 对象静默执行命令
* **活跃时间与地区**：2026-04-15（样本捕获入库；同团伙在约 5 天前另投放同类研发主题样本 `api_reference.chm`） · 归属朝鲜国家级组织 Kimsuky（Emerald Sleet / Velvet Chollima），面向软件研发人员与加密工程目标 · 原文未披露具体发案数、感染量与受害地区统计
* **涉事软件与样本**：伪装文件名 `Condor_API-1.chm`（16,311 字节 / 16.3 KB 标准 ITSF LZX 压缩帮助文档；同系列前序样本 `api_reference.chm`，13,254 字节） · 归属家族 `Kimsuky-DevAPI-CHM`（`Kimsuky`） · 内嵌内部帮助路径 `/page_1.html`、`/wallet.hhc`、`/wallet.hhk` · 触发组件 Microsoft HTML Help Executable（`hh.exe`）及 HTML Help `Shortcut` ActiveX 控件（`CLSID:adb880a6-d8ff-11cf-9377-00aa003b7a11`） · SHA-256：`a32e2d400bb7feb63d29738d6a31959228530974fe928b9c48787fadaf17d8a0` · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Kimsuky-DevAPI-CHM_a32e2d400bb7_a32e2d400bb7feb63d29738d6a31959228530974fe928b9c48787fadaf17d8a0.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Kimsuky-DevAPI-CHM_a32e2d400bb7feb6.chm`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装 SDK/API 接口文档投递研发目标

* **行为序列与强迫交互**：
  1. 不同于以往面向外交政策研究人员、记者或智库学者的媒体约稿话术，2026 年春季 Kimsuky 将其 `.chm` 鱼叉投递扩展至软件开发与加密工程场景，冒充技术合作方或接口联调需求，向研发人员投递名为 `Condor_API-1.chm` 的帮助文档（与 5 天前同系列样本 `api_reference.chm` 形成连续投递序列）。
  2. 攻击者将帮助文档项目内部目录结构与索引主题设为 `wallet`（`/wallet.hhc`、`/wallet.hhk`），贴合加密钱包或支付接口联调诱饵设定，降低工程师防备。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：诱导双击打开 CHM 触发 `hh.exe` 渲染页面

* **行为序列与强迫交互**：
  1. 受害研发人员为查阅所谓的 API 说明或钱包对接文档，在 Windows 资源管理器中双击打开 `Condor_API-1.chm`。
  2. Windows 自动调用系统合法 HTML Help 查看器 `hh.exe` 解析该 ITSF 容器，解压缩 LZX 流并渲染默认页面 `/page_1.html`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：隐藏 `Shortcut` ActiveX 对象自动触发命令执行与窃密

* **行为序列与强迫交互**：
  1. `/page_1.html` 加载后，利用 CHM 内部 HTML 与隐藏的 HTML Help `Shortcut` ActiveX 对象（`CLSID:adb880a6-d8ff-11cf-9377-00aa003b7a11`）通过 `Click()` 自动触发预设脚本命令，无需受害者在帮助窗口内进行额外交互。
  2. 在 `hh.exe` 进程上下文中静默派生系统命令脚本执行，植入 Kimsuky 侦察后门并针对研发主机的源码、SSH 密钥及云凭据实施窃取。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **ITSF 编译帮助容器结构静态解析（实样 `a32e2d40...chm`，16,311 字节）**：
  * 文件头为标准 Microsoft Info-Tech Storage Format 魔数 `49 54 53 46`（`ITSF`），后接 `ITSP`、`PMGL` 目录页及 `LZXC` 压缩变换标识，编译工具链特征为 `HHA Version 4.74.8702`（字体配置 `Arial, 9, 000`）。
  * 直接从实样索引流与目录表提取的内部路径与结构条目如下：
```text
Header Magic   : ITSF (49545346) / ITSP / PMGL / LZXC
Compiler       : HHA Version 4.74.8702
Internal Paths : /page_1.html
                 /wallet.hhc
                 /wallet.hhk
                 /#IDXHDR, /#ITBITS, /#STRINGS, /#SYSTEM, /#TOPICS, /#URLSTR, /#URLTBL
                 /$FIftiMain, /$OBJINST, /$WWAssociativeLinks/, /$WWKeywordLinks/
DataSpace      : ::DataSpace/Storage/MSCompressed/Content
                 ::DataSpace/Storage/MSCompressed/Transform/{7FC28940-9D31-11D0-9B27-00A0C91E9C7C}/InstanceData/ResetTable
```
* **静态对抗与检测边界特征**：
  * **LZX 压缩隐藏**：核心载荷页面 `/page_1.html` 位于 `MSCompressed/Content` 的 LZX 压缩流内（实样整体可打印字符占比仅 `0.162`），未解包 LZX 流前无法从顶层明文直接匹配 `Shortcut` ActiveX `CLSID` 或外联 C2 脚本命令。
  * **主题路径指纹**：未压缩的目录索引流中保留了明文主题文件名 `/wallet.hhc`、`/wallet.hhk` 与 `/page_1.html`，结合 `ITSF` 编译帮助格式构成可识别的开发者/加密钱包主题 CHM 诱饵指纹。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇由原样本归档记录及本地实样静态逆向直接整理，关联父级事件档案 `wiki/[APT攻击] APT Campaigns/[APT] Kimsuky假冒Daily NK韩文媒体邮件诱开CHM触发Shortcut窃密.md`）
* **真实下载样本**：
  * 来源池：`live_malwarebazaar` · SHA-256：`a32e2d400bb7feb63d29738d6a31959228530974fe928b9c48787fadaf17d8a0`
  * 本地样本总库原始归档：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Kimsuky-DevAPI-CHM_a32e2d400bb7_a32e2d400bb7feb63d29738d6a31959228530974fe928b9c48787fadaf17d8a0.zip`
  * 本地样本总库解包实样：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Kimsuky-DevAPI-CHM_a32e2d400bb7feb6.chm`
