# [sample] Windows_202603_DanaBot_InteriorDesign_ConhostHeadless_DualIPCurl_LNK_5fcb32e1（DanaBot 室内设计交付稿主题 LNK 投递器：conhost 无头隐藏与双 IP 拆分加载链）

* **攻击类型**：其他用户行为诱骗（设计交付文档双扩展名伪装、`conhost --headless` 无窗口隐藏与双 IP 拆分下载 · Initial Access / Execution / Defense Evasion）
* **活跃时间与地区**：2026-03-14 首次捕获（MalwareBazaar 收录，标签 `DanaBot, lnk`） · 面向设计交付与商务办公场景的 Windows 用户；具体受害地域、感染量及涉案金额原档案未披露 · 样本体积 `2,164` 字节
* **涉事软件与样本**：
  * **交付载体与伪装外观**：原档案记录原始交付文件名 `Completed Interior Design.pdf.lnk`（Windows ShellLink `.lnk`，`2,164` 字节，魔数 `0x4c000000`，含 `IsUnicode` 标志）；`IconLocation` 指向 `%SystemRoot%\system32\shell32.dll`（索引 `0`）
  * **进程隐藏重定向**：`EnvironmentVariableDataBlock (0xA0000001)` 将执行载体重定向至 `%SystemRoot%\System32\conhost.exe`，`WorkingDir` 设为 `%SystemRoot%\System32`，通过 `--headless` 参数抑制控制台窗口弹出
  * **恶意家族**：`DanaBot`（`DanaBot-ConhostHeadless-LNK`）
  * **双裸 IP 载荷源与落地路径（已去活）**：配置/数据载荷 `hxxp://213[.]165[.]47[.]137:8080/payload` -> `%TEMP%\msupd[.]bin`；可执行加载器 `hxxp://213[.]165[.]45[.]163/dropper` -> `%TEMP%\msupd[.]exe`
  * **SHA-256**：`5fcb32e1f7ed6c0419b687398b2856cb1f5f7040c3eb7585d986119a6c85472e`（加密归档 ZIP SHA-256：`ee1dde5ad5be1b161ece5093d899cf7e1b68e8242916d96adf89d63bbf42da14`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/DanaBot-ConhostHeadless-LNK_5fcb32e1f7ed_5fcb32e1f7ed6c0419b687398b2856cb1f5f7040c3eb7585d986119a6c85472e.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/DanaBot-ConhostHeadless-LNK_5fcb32e1f7ed6c04.lnk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：室内设计成品交付稿主题诱饵投递

* **行为序列与强迫交互**：
  1. 攻击者以工程与设计对接命名风格投递双扩展名快捷方式 `Completed Interior Design.pdf.lnk`，利用项目交付查收需求诱导目标用户双击打开。
  2. 样本配置系统通用图标路径并隐藏 `.lnk` 后缀表象，在桌面及资源管理器中伪装为普通业务文档。
* **真实诱骗原话 / 界面文案**：

> **【原文披露之投递文件名与伪装图标配置（提取自本地 LNK 实样）】**
> * 交付文件名：`"Completed Interior Design.pdf.lnk"`（英语：“已完成的室内设计方案.pdf.lnk”）
> * 图标字段配置：`"%SystemRoot%\system32\shell32.dll"`（索引 `0`）

#### 阶段 2：借 `conhost.exe --headless` 隐藏控制台执行流

* **行为序列与强迫交互**：
  1. 与传统直接指向 `cmd.exe` 的快捷方式不同，该样本通过 `EnvironmentVariableDataBlock` 重定向拉起 Windows 终端宿主 `conhost.exe`，并在参数首部启用 `--headless` 无头模式。
  2. 借系统原生无窗口标志彻底消除控制台黑框闪烁，使后台后续命令在用户零感知状态下静默运行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：双独立裸 IP 分别下载配置块与假更新加载器

* **行为序列与强迫交互**：
  1. 在无头终端上下文中，命令流调用内置 `curl.exe` 先后访问两个不同的境外裸 IP 地址：首先自 `213[.]165[.]47[.]137:8080` 拉取辅助数据文件保存至 `%TEMP%\msupd[.]bin`，随后自 `213[.]165[.]45[.]163` 下载主投递程序保存至 `%TEMP%\msupd[.]exe`。
  2. 通过将加载器本体与配置载荷拆分部署于独立主机，降低单点封堵或单包静态特征暴露对投毒链条的影响。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：静默启动假更新程序并接入 `DanaBot`（基于原档案情报归因）

* **行为序列与强迫交互**：
  1. 两个组件均落盘后，命令行以后台静默方式拉起 `%TEMP%\msupd[.]exe` 完成加载衔接。
  2. 依据原档案及来源池标签（`DanaBot`），`DanaBot` 模块化木马常用于后续浏览器注入、敏感凭据盗取与 VNC 远控操作（二阶段载荷位于外部裸 IP，未内置于本地 `2,164` 字节 `.lnk` 单包）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **ShellLink 无头终端重定向与双 IP 投递结构锚点（提取自本地 `.lnk` 实样）**：
```text
Container       : Windows ShellLink (.lnk), 2,164 bytes, Magic 0x4c000000
LinkFlags       : 0x2f0 (HasWorkingDir | HasArguments | HasIconLocation | IsUnicode | HasExpString)
Target Redirect : ExtraBlock 0xA0000001 -> %SystemRoot%\System32\conhost.exe
Headless Mode   : Arguments 首部启用 "--headless" 隐藏终端窗口并串联内部命令流
Split Staging   : 213[.]165[.]47[.]137:8080/payload -> %TEMP%\msupd[.]bin
                  213[.]165[.]45[.]163/dropper      -> %TEMP%\msupd[.]exe (假更新名)
```
* **对抗原理与防御缓解**：
  * **核心对抗机制（Initial Access / Execution / Defense Evasion）**：采用“`conhost.exe --headless` 替代直接调用 `cmd.exe` 实现零窗口隐藏 + 双裸 IP 拆分下载假更新组件”，规避针对传统命令行黑框及单一 URL 静态规则的检测。
  * **防御缓解措施**：重点监控非常规父进程或 `.lnk` 携带 `--headless` 参数拉起 `conhost.exe` 及其派生命令解释器的行为；阻断终端命令行工具直接向无域名裸 IP 下载并立即从 `%TEMP%` 启动可执行文件的行为链。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原样本归档记录及本地落盘实样静态分析整理）
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/5fcb32e1f7ed6c0419b687398b2856cb1f5f7040c3eb7585d986119a6c85472e/](https://bazaar.abuse.ch/sample/5fcb32e1f7ed6c0419b687398b2856cb1f5f7040c3eb7585d986119a6c85472e/)
  * **SHA-256**：`5fcb32e1f7ed6c0419b687398b2856cb1f5f7040c3eb7585d986119a6c85472e`（加密归档 ZIP SHA-256：`ee1dde5ad5be1b161ece5093d899cf7e1b68e8242916d96adf89d63bbf42da14`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/DanaBot-ConhostHeadless-LNK_5fcb32e1f7ed_5fcb32e1f7ed6c0419b687398b2856cb1f5f7040c3eb7585d986119a6c85472e.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/DanaBot-ConhostHeadless-LNK_5fcb32e1f7ed6c04.lnk`
  * **关联本地历史归档路径**：[5fcb32e1f7ed6c0419b687398b2856cb1f5f7040c3eb7585d986119a6c85472e.lnk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/5fcb32e1f7ed6c04/5fcb32e1f7ed6c0419b687398b2856cb1f5f7040c3eb7585d986119a6c85472e.lnk)；[5fcb32e1f7ed6c0419b687398b2856cb1f5f7040c3eb7585d986119a6c85472e.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/5fcb32e1f7ed6c0419b687398b2856cb1f5f7040c3eb7585d986119a6c85472e.zip)
