# [sample] Windows 2026-06 仿冒或失陷域 saipem[.]my WebDAV 假 PDF 图标快捷方式 .url（远程 .pdf.vbs 投递实样 · 94bf3096）

* **攻击类型**：其他用户行为诱骗（Internet Shortcut 图标伪装与 WebDAV/UNC 远程脚本执行 / Shortcut Masquerading & Remote Execution）
* **活跃时间与地区**：2026-06-05 首次捕获（MalwareBazaar 归档） · 面向 B2B 采购场景 Windows 终端；样本远端路径指向 `saipem[.]my`（马来西亚企业相关域名，仅由 `.url` 载体无法确证系失陷站点或仿冒域名），公开档案未披露具体受害数量与涉案金额
* **涉事软件与样本**：
  * **诱饵载体文件名**：`List of Required items and Services.url`（Windows Internet Shortcut `.url` 文本，实测 `259` 字节）
  * **样本标签与归类**：`WebDAV-URL-PDFIcon-Abuse`
  * **远端 UNC 目标（已去活/仅作记录）**：`file:///\\saipem[.]my\Downloads\List of Required items and Services[.]pdf[.]vbs`
  * **图标伪装配置**：`IconFile=C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe`、`IconIndex=11`、`Prop3=19,9`
  * **SHA-256**：`94bf3096bc61b186dcdabd32b53b09d6276aeff08acb9b0bec9b3f234b4e4559`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/WebDAV-URL-PDFIcon-Abuse_94bf3096bc61_94bf3096bc61b186dcdabd32b53b09d6276aeff08acb9b0bec9b3f234b4e4559.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/WebDAV-URL-PDFIcon-Abuse_94bf3096bc61b186.url`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：以采购清单命名与 Edge PDF 图标伪装投递 `.url` 快捷方式

* **行为序列与强迫交互**：
  1. 依据原档案记录，攻击者围绕 B2B 采购场景投递仅 259 字节的快捷方式文件 `List of Required items and Services.url`，规避邮件网关对可执行脚本附件（`.vbs`/`.js`）的直接拦截。
  2. 该 `.url` 显式指向本机 Microsoft Edge 主程序的第 11 号图标资源（`IconIndex=11`），在 Windows 资源管理器中呈现为红色 PDF 文档图标，诱导收件人将其误判为待核对的采购清单 PDF。
* **真实诱骗原话 / 界面文案**：

> **【诱饵交付文件名与伪装图标文档名（提取自本地实样）】**
> * 交付文件名：`"List of Required items and Services.url"`（英语：“所需物品与服务清单”）
> * 远端伪装双扩展文档名：`"List of Required items and Services.pdf.vbs"`

#### 阶段 2：用户双击触发 Windows 透明挂载远程 WebDAV/SMB 共享

* **行为序列与强迫交互**：
  1. 受害者双击图标后，Windows Shell 解析 `[InternetShortcut]` 中的 `file:///` UNC 路径，通过 WebClient（WebDAV）或 SMB 协议透明连接远端域名 `saipem[.]my` 下的 `Downloads` 目录，无需用户在浏览器手动下载。
* **真实诱骗原话 / 界面文案**：原文未披露邮件正文或弹窗话术。

#### 阶段 3：跨网拉起双扩展 `.pdf.vbs` 恶意脚本

* **行为序列与强迫交互**：
  1. 当远端 `List of Required items and Services.pdf.vbs` 可达时，Windows 在默认隐藏已知扩展名的界面习惯下诱导执行该远程 VBScript（由 `wscript.exe` 解释运行）。
  2. 静态分析边界说明：本地实样仅包含 259 字节 `.url` 快捷方式载体，远端 `.pdf.vbs` 脚本本体与最终下载载荷未随同归档，后续具体恶意家族与 C2 行为无法仅由该 `.url` 字节核验。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：后续远控或窃密载荷落地（依据原档案推断）

* **行为序列与强迫交互**：
  1. 依据原档案与同模式 WebDAV `.url` 攻击簇归属，远端 `.vbs` 脚本通常承担二阶段载荷拉取与持久化任务，进一步部署远控或窃密木马。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **图标欺骗与远程 UNC 调用机制（提取自本地实样 `94bf3096...url`，259 字节）**：
  * **Edge PDF 图标伪装**：借助系统本地合法二进制 `msedge.exe` 的 `IconIndex=11` 资源索引伪造高可信 PDF 文件视觉外观，结合 `.pdf.vbs` 双扩展名降低用户风险感知。
  * **无附件脚本边界穿透**：将真实可执行脚本置于远端 `file:///` UNC 路径，使邮件网关仅检视 259 字节纯文本 INI 配置，绕过针对 `.vbs`/`.exe` 附件的内容查杀与静态沙箱。
* **非功能性结构摘要与防御缓解**：

```text
Format       : Windows InternetShortcut INI (259 bytes, plaintext)
Target URI   : file:///\<remote_host: saipem[.]my>\Downloads\<decoy_name>.pdf.vbs
Icon Spoof   : IconFile=...\msedge.exe | IconIndex=11 (PDF document icon masquerade)
```

  * **防御缓解**：端侧门控应对指向公网域名或 IP 的 `file:///` UNC 路径（尤其目标扩展名为 `.vbs`、`.js`、`.hta`、`.exe`）且借用浏览器图标索引的 `.url` 文件直接拦截；主机层应限制或监控 `explorer.exe` 通过 WebDAV/SMB 远程共享直接拉起脚本宿主 `wscript.exe`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原有样本档案及本地实样 `WebDAV-URL-PDFIcon-Abuse_94bf3096bc61b186.url` 静态核验整理）
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/94bf3096bc61b186dcdabd32b53b09d6276aeff08acb9b0bec9b3f234b4e4559/](https://bazaar.abuse.ch/sample/94bf3096bc61b186dcdabd32b53b09d6276aeff08acb9b0bec9b3f234b4e4559/)（来源池：`live_malwarebazaar`；原档案记录交付名 `List of Required items and Services.url`）
  * **SHA-256**：`94bf3096bc61b186dcdabd32b53b09d6276aeff08acb9b0bec9b3f234b4e4559`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/WebDAV-URL-PDFIcon-Abuse_94bf3096bc61_94bf3096bc61b186dcdabd32b53b09d6276aeff08acb9b0bec9b3f234b4e4559.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/WebDAV-URL-PDFIcon-Abuse_94bf3096bc61b186.url`
  * **关联本地历史归档路径**：[94bf3096bc61b186dcdabd32b53b09d6276aeff08acb9b0bec9b3f234b4e4559.url](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/94bf3096bc61b186/94bf3096bc61b186dcdabd32b53b09d6276aeff08acb9b0bec9b3f234b4e4559.url)；[94bf3096bc61b186dcdabd32b53b09d6276aeff08acb9b0bec9b3f234b4e4559.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/94bf3096bc61b186dcdabd32b53b09d6276aeff08acb9b0bec9b3f234b4e4559.zip)
