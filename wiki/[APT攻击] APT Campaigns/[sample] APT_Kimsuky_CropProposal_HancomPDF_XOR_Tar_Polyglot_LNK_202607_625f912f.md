# [sample] 2026-07 朝鲜 Kimsuky 农资提案主题多态 LNK 样本（内嵌 Hancom PDF 诱饵与后台脚本释放）

* **攻击类型**：APT 鱼叉钓鱼与多态快捷方式投递（Windows LNK 内嵌真实 PDF 诱饵 + 隐藏持久化自毁）
* **活跃时间与地区**：2026-07-21（首次捕获） · 韩国涉农企业/机构语境 · 单包本地实证样本（体积 `68,502` 字节）
* **涉事软件与样本**：伪装文件 `작물보호제 공급 검토 품목 제안서.lnk` · 恶意家族 `Kimsuky (Emerald Sleet)` · 内嵌文档 `/Producer (Hancom PDF 1.3.0.515)`（字体 `INPILL`、`HCRBatang-Bold`） · 调用与落地组件 `%windir%\SysWOW64\cmd.exe`、`tar`、`wscript.exe`、`pack_free.js`、`joy_<UUID[:4]>.js`、`C:\ProgramData\Intel_R`、计划任务 `\WinSch_<UUID>` · SHA-256：`625f912f4bdb5df0f2584f6b162c8602e5bb756b4853b94a12b9b9dadc25b915` · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Kimsuky_(Emerald_Sleet)_625f912f4bdb_625f912f4bdb5df0f2584f6b162c8602e5bb756b4853b94a12b9b9dadc25b915.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Kimsuky_(Emerald_Sleet)_625f912f4bdb5df0.lnk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（韩文农资采购提案主题投递）

* **行为序列与强迫交互**：
  1. 攻击者面向韩国涉农机构或企业投递名为 `작물보호제 공급 검토 품목 제안서.lnk` 的 `68,502` 字节多态快捷方式，借助商务供货提案名称诱导目标打开。
* **真实诱骗原话 / 界面文案**：

> **【诱饵文件名文案】**
> * `"작물보호제 공급 검토 품목 제안서.lnk"`（中文直译：“作物保护剂供应评审品目提案书.lnk”）

#### 阶段 2：诱导打开与真实 Hancom PDF 诱饵展示

* **行为序列与强迫交互**：
  1. 受害者双击 `.lnk` 后通过 `%windir%\SysWOW64\cmd.exe` 执行内嵌引导逻辑，按精确文件长度（`0x10B96`）定位自身文件。
  2. 从偏移 `0x173A`（长度 `0xE7DE`）提取出 `59.3 KB` 真实 `%PDF-1.4` 提案文档（韩国 Hancom Office 导出）并在本地释放后立即打开展示，制造“正常打开业务 PDF”的假象。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：加密归档解包与基于主机 UUID 的持久化驻留

* **行为序列与强迫交互**：
  1. 从偏移 `0xFF18`（长度 `0x0C7E`）读取 `3,198` 字节数据并经 `XOR 0xBF` 解码出 `joysun08` 归档，调用 Windows 原生 `tar -xf` 解出 `pack_free.js`。
  2. 创建并施加隐藏与系统属性（`attrib +h +s`）的工作目录（如 `C:\ProgramData\Intel_R`），读取本机 `Win32_ComputerSystemProduct.UUID` 将脚本重命名为 `joy_<4位UUID>.js`，并注册每 `16` 分钟循环执行 `wscript.exe /B /NoLogo` 的计划任务 `\WinSch_<UUID>`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：清除原始快捷方式与文件替换假象

* **行为序列与强迫交互**：
  1. 后台持久化配置完成后，脚本删除临时归档 `joysun08` 与原始 `.lnk` 样本，使用户桌面仅保留一份可正常阅览的真实 `.pdf` 文档。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **多态载体构造与静态核验边界**：本地二进制静态字符串提取可确认 `%windir%\SysWOW64\cmd.exe` 引用以及 Hancom PDF 1.3.0.515 元数据（`INPILL`/`HCRBatang-Bold` 字体），印证了“LNK 携带真实 PDF”的复合结构；偏移 `0xFF18` 处的 `XOR 0xBF` `tar` 载荷与 16 分钟计划任务逻辑源自原归档逆向分析，常规静态字符串层需进一步解析偏移段方可复现。
* **关键字拼接规避**：原归档逆向显示其通过拆分 cmdlet 与程序名字符串（如 `'New-S'+'cheduledT'+'ask'`、`'wsc'+'ript.ex'+'e'`）规避脚本静态监测。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇为本地独立捕获实样静态归档，无外部网页报告链接）。
* **真实下载样本**：
  * MalwareBazaar 样本归档：https://bazaar.abuse.ch/sample/625f912f4bdb5df0f2584f6b162c8602e5bb756b4853b94a12b9b9dadc25b915/
  * SHA-256：`625f912f4bdb5df0f2584f6b162c8602e5bb756b4853b94a12b9b9dadc25b915`
  * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Kimsuky_(Emerald_Sleet)_625f912f4bdb_625f912f4bdb5df0f2584f6b162c8602e5bb756b4853b94a12b9b9dadc25b915.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Kimsuky_(Emerald_Sleet)_625f912f4bdb5df0.lnk`
