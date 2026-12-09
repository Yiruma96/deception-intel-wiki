# [事件] OSX.Tarmac借虚假开发者签名假Flash磁盘映像串联Shlayer双阶段安装向导洪水式弹广告案

* **攻击类型**：高危权限诱导 · 恶意广告重定向与伪造软件更新诱骗（签名假 Flash 安装器串联双阶段木马驻留）
* **活跃时间与地区**：2019 年 1 月（`OSX/Shlayer` 首次在野发现）至 2019 年 10 月 1 日（`OSX/Tarmac` 公开披露） · 定向针对美国、意大利与日本地区 macOS 用户 · 定量指标：原文未披露具体感染人数与涉案金额，但指出攻击者通过试错在意大利找到了收益与安全社区关注度之间的“甜点区（sweet spot）”
* **涉事软件与样本**：伪装应用：假冒 Adobe Flash Player 更新安装器；恶意家族：`OSX/Shlayer`（一阶段加载器）、`OSX/Tarmac`（二阶段载荷）；Apple 开发者证书 ID：`2L27TJZBZM`（签发给疑似虚假身份 `Fajar Budiarto`）；C2 服务器：分析时已关停或迁移（原文未披露具体域名/IP）；发现机构与研究者：Confiant 网络安全专家 Taha Karim

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流

* **行为序列与强迫交互**：
  1. 攻击者面向美国、意大利与日本地区的 macOS 用户投放精密构造的恶意广告（Malvertising）。
  2. 恶意广告在受害者设备浏览器中执行恶意脚本代码，自动将访客重定向至兜售软件更新的恶意网页并弹出升级提示窗口。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 恶意网页向 Mac 用户弹出页面弹窗，兜售软件更新，并将其伪装为 Adobe Flash Player 的官方软件更新（原文描述为“showing popups peddling software updates”“software updates disguised for Adobe Flash Player”）。

#### 阶段 2：诱导进入与下载

* **行为序列与强迫交互**：
  1. 恶意网页在重定向后自动向用户的 macOS 设备下载伪装成 Adobe Flash Player 更新的安装器文件。
  2. 该假冒 Flash Player 安装器携带有效的 Apple 开发者证书签名（证书 ID `2L27TJZBZM`，签发对象为疑似虚假身份 `Fajar Budiarto`），以此绕过 macOS 对潜在恶意软件的默认安装前安全筛查机制。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段下载界面与签名提示的具体逐字文案。

#### 阶段 3：端内安装交互与双阶段载荷释放

* **行为序列与强迫交互**：
  1. 受害者被诱导运行并安装该假冒 Adobe Flash Player 更新程序，凭借其携带的 `2L27TJZBZM` 开发者签名得以更顺畅地在系统安全机制下完成驻留。
  2. 安装后，首先在受害者系统中植入一阶段恶意软件 `OSX/Shlayer`（2019 年 1 月已在野活跃）。
  3. 随后由 `OSX/Shlayer` 作为载体，将二阶段载荷 `OSX/Tarmac` 进一步下载并安装至受害者 macOS 设备中。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段安装向导内部的具体弹窗提示或逐字文案。

#### 阶段 4：系统信息回传与协同广告轰炸

* **行为序列与强迫交互**：
  1. `OSX/Tarmac` 在感染端收集受害者计算机的硬件配置详细信息，并尝试向其命令与控制（C2）服务器回传（研究人员分析样本时该 C2 已下线，推测可能已迁移至新地址）。
  2. `OSX/Shlayer` 与 `OSX/Tarmac` 两个恶意软件家族在受感染的 Mac 设备上协同运作，向设备洪水般推送大量垃圾推广广告（flood the infected device with spam advertising）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段投放广告的具体页面文案。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * ['Tarmac' malware hits Mac computers through malvertising and signed fake Flash installer](https://www.confiant.com/news/tarmac-malware-hits-mac-computers-through-malvertising)
