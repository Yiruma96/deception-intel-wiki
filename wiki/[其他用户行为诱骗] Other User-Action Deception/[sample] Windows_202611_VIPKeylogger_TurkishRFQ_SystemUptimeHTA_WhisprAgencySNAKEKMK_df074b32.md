# [sample] Windows_202611_VIPKeylogger_TurkishRFQ_SystemUptimeHTA_WhisprAgencySNAKEKMK_df074b32（2026-11-25 伪装土耳其采购邀标最小化 HTA 静默加载器实样）

* **攻击类型**：其他用户行为诱骗 · 外贸采购邀标文件名诱饵、最小化无窗 HTA 混淆及远程脚本拉取（Initial Access / Execution / Defense Evasion）
* **活跃时间与地区**：2026-11-25 首次捕获（MalwareBazaar 归档） · 面向土耳其语 B2B 采购外贸场景；具体受害人数与涉案金额未披露
* **涉事软件与样本**：原始交付元数据名 `ALMA TEKLİF İSTEĞİ.hta`（纯文本 HTA，实测 `21,743` 字节） · 恶意家族标注 `VIPKeylogger` / `VIPKeylogger-SystemUptime-HTA` · 远程载荷域名与路径（已去活）：`hxxps://whispragency[.]com/cnokulg/nlcayps/knarics/SNAKEKMK[.]ps1`（与同源 `FormBook` 样本 `c3a4cac3` 共用同一托管目录） · 样本 SHA-256：`df074b32c21f3519e2e8af8ca245b5acd9dedf7408dfb9c6714309d854910afd`（归档 ZIP SHA-256：`71b11998fb0c4880067bd94d6a4491419467e81d64abe04051dc60c25281a9ae`，`6,842` 字节） · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/VIPKeylogger-SystemUptime-HTA_df074b32c21f_df074b32c21f3519e2e8af8ca245b5acd9dedf7408dfb9c6714309d854910afd.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/VIPKeylogger-SystemUptime-HTA_df074b32c21f3519.hta`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：土耳其语采购邀标文件投递

* **行为序列与强迫交互**：
  1. 依据原档案元数据记录，攻击者将 HTA 脚本命名为土耳其语采购报价请求（`ALMA TEKLİF İSTEĞİ.hta`），借 B2B 询价业务往来诱导企业人员双击开启。
  2. 样本自身不含可见网页表单或密码输入框，主要依赖外部邮件上下文与诱饵文件名完成初始触发。
* **真实诱骗原话 / 界面文案**：

> **【伪装投递文件名（原档案元数据记录）】**
> * `"ALMA TEKLİF İSTEĞİ.hta"`（土耳其语：“采购报价请求.hta”）

#### 阶段 2：最小化无边框窗口掩护与自动触发

* **行为序列与强迫交互**：
  1. 宿主打开 HTA 后，标签属性将窗口设置为最小化、无边框、无标题栏且不在任务栏显示，主体页面完全留白以隐藏运行态。
  2. 窗口标称名称伪装为系统组件 `System Uptime`，并在页面加载事件中立即唤醒混淆脚本，避免引起用户警觉。
* **真实诱骗原话 / 界面文案**：

> **【窗口与进程伪装标识（提取自本地实样）】**
> * 应用与页面标题：`"System Uptime"`（英语：“系统运行时间”）

#### 阶段 3：运行时解码与远程脚本拉取

* **行为序列与强迫交互**：
  1. 内嵌脚本经多层字符串查表与编码还原出核心逻辑，利用内置组件发起网络请求，从 `whispragency[.]com` 目录下载二阶段脚本 `SNAKEKMK.ps1`。
  2. 该路径与另一波 `FormBook` 投递活动使用完全相同的远程目录结构，反映出同一基础设施向多种窃密家族分发载荷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：静默执行与痕迹清理边界

* **行为序列与强迫交互**：
  1. 拉取成功后将载荷以随机文件名暂存至临时目录，通过隐藏参数拉起脚本解释器执行，并在延时后尝试清理临时文件与关闭宿主窗口。
  2. 依据原档案情报记录，二阶段载荷用于部署 `VIPKeylogger` 窃取击键与凭据；因远端 `.ps1` 未随单包落盘，本地实样仅证实第一阶段下载器行为。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **对抗架构概念**：
  * **最小化隐身容器**：结合 `HTA:APPLICATION` 的最小化及隐藏任务栏属性消除交互界面可见性，绕开依赖显著弹窗 UI 的人工识别。
  * **字符串表与流编码混淆**：将组件调用名与关键执行参数拆散并编码至运行时数组，规避静态关键词直接匹配，仅保留基础入口结构。
* **防御缓解措施**：
  * 禁用办公终端对 `.hta` 附件的默认关联运行，并对无界面、最小化启动的 `mshta.exe` 发起外连请求及落地执行临时脚本的行为实施进程链路阻断。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本案依据原样本档案记录及本地归档实样静态核验整理）。
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/df074b32c21f3519e2e8af8ca245b5acd9dedf7408dfb9c6714309d854910afd/](https://bazaar.abuse.ch/sample/df074b32c21f3519e2e8af8ca245b5acd9dedf7408dfb9c6714309d854910afd/)
  * **完整 SHA-256**：`df074b32c21f3519e2e8af8ca245b5acd9dedf7408dfb9c6714309d854910afd`（`21,743` 字节；原始归档 ZIP SHA-256：`71b11998fb0c4880067bd94d6a4491419467e81d64abe04051dc60c25281a9ae`，`6,842` 字节）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/VIPKeylogger-SystemUptime-HTA_df074b32c21f_df074b32c21f3519e2e8af8ca245b5acd9dedf7408dfb9c6714309d854910afd.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/VIPKeylogger-SystemUptime-HTA_df074b32c21f3519.hta`
