# [事件] WarmCookie借被黑网站弹出高仿Chrome必装更新全屏遮罩诱导运行加载器案

* **攻击类型**：高危权限诱导 · 被黑正规网站覆写假更新遮罩与 JScript/PowerShell 驱动下载远控后门
* **活跃时间与地区**：2024 年 5 月中旬由安全研究员 `@kevross33` 与 `Gi7w0rm` 披露、2024 年 6 月 12 日 G DATA 发布深度逆向报告、2024 年 10 月 2 日 Broadcom（Symantec）通报法国地区新一轮活跃投放 · 波及欧洲（法国等）及全球访问高权重被黑网站的 Windows 终端用户
* **涉事软件与样本**：
  * **伪装载体与投放途径**：遭入侵的高权重正规网站（多为 WordPress 站点，恶意代码注入 jQuery 等 JS 库或首页），弹出高仿 `Google Chrome`、`Java`、`VMware` 软件更新提示
  * **恶意家族与归因**：`BadSpace` / `WarmCookie`（Windows PE32+ DLL 后门），投递链与网页 C2 基础设施被 Group-IB 及 Broadcom 关联至 `SocGholish`（Broadcom 简报拼作 `SocGolish`）假更新投递生态
  * **代表性样本 SHA-256**（G DATA 原文收录多组网页注入、JScript 与 DLL 变体）：网页注入脚本 `2b4d7ed8d12d34cbf5d57811ce32f9072845f5274a2934221dd53421c7b8762b`、`f3fed82131853a35ebb0060cb364c89f42f55e357099289ca22f7af651ee2c48`；JScript 释放器（含 `.pdf.js` 等双扩展名伪装）`c64cb9e0740c17b2561eed963a4d9cf452e84f462d5004ddbd0e0c021a8fdabc`、`9786569f7c5e5183f98986b78b8e6d7afcad78329c9e61fb881d3d0960bc6a15`；BadSpace/WarmCookie 后门 DLL `6a195e6111c9a4b8c874d51937b53cd5b4b78efc32f7bb255012d05087586d8f`
  * **网络基础设施**：网页投递 C2 域名 `uhsee[.]com`、`kongtuke[.]com`；后门回连 C2 IP `80.66.88.146`、`185.49.69.41`
  * **滥用系统机制**：Windows Script Host（`WScript`）、PowerShell 静默下载、`rundll32.exe` 代理加载、计划任务持久化

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：高权重正规网站遭代码注入与首次访客指纹探测

* **行为序列与强迫交互**：
  1. 攻击者入侵高权重正规网站（常见于 WordPress 站点），将恶意前端脚本植入 jQuery 等 JavaScript 库或站点首页中。
  2. 受害者正常访问该网址时，注入脚本先写入 Cookie 以判断是否首次访问；若为首次访问，则收集设备类型、IP 地址、来源页（referrer）、User-Agent、域名与地理位置等参数，经 `XMLHttpRequest` 向网页 C2 服务器发起请求。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 1 实景（报告原图）：G DATA 还原的 BadSpace/WarmCookie 感染链，展示被黑网站经 C2 覆盖「Update Google Chrome」假更新页并下发 JScript 经 WScript 启动后门的全流程](../../assets/report_screenshots/p1_perm/blog-gdatasoftware-com-83df2f44c4_ffed296c.png)

#### 阶段 2：动态覆写原网页弹出高仿 Chrome 等必装更新提示

* **行为序列与强迫交互**：
  1. 网页 C2 校验访客条件并返回恶意响应载荷（未返回加载错误时），前端脚本直接覆写受害者原本访问的正规页面内容。
  2. 覆写后的页面呈现高仿 `Google Chrome` 浏览器更新提示窗口（2024 年 10 月针对法国的活动中同步扩展至 `Java` 与 `VMware` 更新诱饵），借原站点域名信誉迫使用户点击下载更新文件。
* **真实诱骗原话 / 界面文案**：

> **【假浏览器更新页面标题原文（核验自 G DATA 攻击链原图）】**
> * `"Update Google Chrome"`（更新 Google Chrome）
>
> **【原文转述话术】**
> * 被篡改网站在原地址直接向访客弹出高仿更新提示，宣称其 Google Chrome 浏览器、Java 或 VMware 软件需要立即更新，诱导点击下载所谓更新包。

#### 阶段 3：诱导下载双扩展名 JScript 脚本并手动执行加载器

* **行为序列与强迫交互**：
  1. 受害者点击更新提示（或由 C2 直接触发下载）后，浏览器将高度混淆的 JScript 释放器（部分采用 `.pdf.js` 等双扩展名伪装）或后续载荷保存至本地。
  2. 受害者双击打开下载文件后，Windows Script Host（`WScript`）解释运行 JScript，动态拼装并触发 PowerShell 静默下载 `BadSpace` / `WarmCookie` 后门 DLL，短暂延迟后交由 `rundll32.exe` 加载运行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：反沙箱探测、计划任务驻留与远控窃密收割

* **行为序列与强迫交互**：
  1. 后门 DLL 启动后先对主机环境开展反沙箱启发式校验并创建样本专属互斥量，通过后自复制至用户或公共应用数据目录并创建计划任务实现持久化驻留。
  2. 随后后门向 C2 发送携带加密主机指纹的 HTTP Cookie 完成上线，并进入 7 条指令的远控循环，支持采集硬件与已安装软件清单、屏幕截图、执行系统命令、读写文件以及按需清除持久化任务。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **多层脚本混淆与无落地拼接执行**：初始 JScript 释放器综合使用数组移位重映射与脚本压缩混淆（疑似借助公开混淆器与压缩工具），每个样本采用独立的偏移参数，运行时在内存中动态还原 PowerShell 下载逻辑并经 `rundll32.exe` 启动载荷，规避静态关键字检测。
* **RC4 字符串加密与多维反沙箱校验**：`BadSpace` / `WarmCookie` PE32+ DLL 未加壳但对所有字符串及 Windows API 名称实施 RC4 加密，运行时经 `LoadLibraryW` 与 `GetProcAddress` 动态解析调用；主逻辑执行前检查临时目录与应用数据目录数量、已安装程序条目数、处理器核心数及内存状态，各样本阈值动态变化以对抗分析沙箱。
* **Cookie 指纹上线与轻量化后门控制**：后门初始心跳将主机名、DNS 域、卷序列号派生标识、系统版本、用户名及会话加密信息加密编码后置于 HTTP Cookie 中（即 `WarmCookie` 别名来源），并配合含异常空格特征的伪造 User-Agent（即 `BadSpace` 名称来源），通过数字指令码驱动信息收集、截屏、命令执行与文件传输。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Backdoor BadSpace delivered by high-ranking infected websites - G DATA](https://blog.gdatasoftware.com/2024/06/37947-badspace-backdoor)
  * [Fake Update Campaign Delivering WarmCookie Malware - Broadcom](https://www.broadcom.com/support/security-center/protection-bulletin/fake-update-campaign-delivering-warmcookie-malware)
