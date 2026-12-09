# [sample] ClickFix_macOS_TmpUpdateDropper_58cb0b62（170 字节 macOS ClickFix 终端单行下载器实样）

* **攻击类型**：macOS ClickFix 终端粘贴载荷 · 临时目录暂存下载、Gatekeeper 隔离属性清除与无签名执行
* **活跃时间与地区**：2025–2026（`live_malwarebazaar`） · 面向 macOS 终端用户；原档案未披露具体受害国家、感染量与涉案金额
* **涉事软件与样本**：
  * **载荷文件名与体积**：`58cb0b629ff837a841f5ff070bff443e9dccc7e10ee2cab1805d994816efc00a.sh`（`170` 字节纯明文 Shell 命令，无签名）
  * **恶意家族**：`ClickFix-macOSDropper`
  * **远端下载端点（已去活）**：`hxxps://54654[.]alphacinder[.]digital/apps[.]bin`（本地落地名 `update`）
  * **SHA-256**：`58cb0b629ff837a841f5ff070bff443e9dccc7e10ee2cab1805d994816efc00a`
  * **本地样本总库路径**：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/macOS/malicious_samples/raw_archives/ClickFix-macOSDropper_58cb0b629ff8_58cb0b629ff837a841f5ff070bff443e9dccc7e10ee2cab1805d994816efc00a.zip`；`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/macOS/malicious_samples/payloads/ClickFix-macOSDropper_58cb0b629ff837a8.sh`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：上游假验证页剪贴板注入入口

* **行为序列与强迫交互**：
  1. 该 `170` 字节明文 Shell 脚本作为 ClickFix 剪贴板注入链路的核心执行段，依赖上游假验证网页诱骗 macOS 用户打开 `Terminal` 并粘贴回车执行（本单包样本本身不包含前端网页与界面文本）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（诱骗 UI 位于上游网页，未包含于当前 `170` 字节脚本实体内）。

#### 阶段 2：易失临时目录拉取二阶段文件

* **行为序列与强迫交互**：
  1. 命令由 `/bin/sh -c` 启动后，立即切换当前工作目录至系统环境变量 `${TMPDIR:-/tmp}` 指向的易失临时路径，避免在应用目录或启动项留下初期文件痕迹。
  2. 随后通过静默模式 `curl` 从远端地址 `hxxps://54654[.]alphacinder[.]digital/apps[.]bin` 下载二阶段载荷并保存为伪装名称 `update`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（全程静默拉取，无标准输出回显）。

#### 阶段 3：清除扩展隔离属性并直接运行

* **行为序列与强迫交互**：
  1. 载荷落地后，脚本调用 `xattr -c` 清除 `update` 文件上的扩展属性（涵盖 `com.apple.quarantine` 隔离标志），借此绕过 macOS Gatekeeper 对未签名外部下载程序的首次运行拦截。
  2. 紧接着为 `update` 赋予可执行权限并立即就地拉起运行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：下游远端二阶段载荷边界

* **行为序列与强迫交互**：
  1. 远端二阶段可执行体 `apps[.]bin` 未落入本次本地取证样本包内，脚本静态字节层面止步于无校验拉起 `./update`；其下游假系统口令弹窗或凭据窃取功能依赖外部情报及父事件上下文补充关联。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **极简二段式无持久落盘设计**：脚本全长仅 `170` 字节，未配置 `LaunchAgent` 等持久化项，仅利用 `${TMPDIR:-/tmp}` 作为瞬时中转区拉取并命名伪装文件 `update`，降低静态检测特征体积与持久化扫描暴露面。
* **Gatekeeper 隔离标记抹除机制**：通过将下载步骤与 `xattr -c` 属性清除、权限赋予及即时执行串联为单条 Shell 执行链，使受害者在终端粘贴的动作直接获得绕过公证校验的执行权；防御侧需重点拦截终端进程在临时目录写入可执行体后紧随 `xattr` 清除与立即执行的异常进程链。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本案为基于本地落地 Shell 实样的静态逆向档案；关联背景可参见 `wiki/[ClickFix命令诱导] ClickFix Inducement/[事件] 假验证页识别macOS诱导终端粘贴命令投递MacSync与AMOS.md`）。
* **真实下载样本**：
  * **来源池**：`live_malwarebazaar`（家族分类：`ClickFix-macOSDropper`；归档内文件名 `58cb0b629ff837a841f5ff070bff443e9dccc7e10ee2cab1805d994816efc00a.sh`）
  * **SHA-256**：`58cb0b629ff837a841f5ff070bff443e9dccc7e10ee2cab1805d994816efc00a`
  * **本地样本总库路径**：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/macOS/malicious_samples/raw_archives/ClickFix-macOSDropper_58cb0b629ff8_58cb0b629ff837a841f5ff070bff443e9dccc7e10ee2cab1805d994816efc00a.zip`；`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/macOS/malicious_samples/payloads/ClickFix-macOSDropper_58cb0b629ff837a8.sh`
