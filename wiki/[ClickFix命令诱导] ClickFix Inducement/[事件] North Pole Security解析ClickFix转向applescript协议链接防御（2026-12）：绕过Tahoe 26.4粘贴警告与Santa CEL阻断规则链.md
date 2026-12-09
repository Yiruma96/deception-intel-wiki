# [事件] North Pole Security解析ClickFix转向applescript协议链接防御（2026-12）：绕过Tahoe 26.4粘贴警告与Santa CEL阻断规则链

* **攻击类型**：macOS 协议深链诱导与脚本执行（ClickFix 滥用 `applescript://` 绕过系统粘贴告警）
* **活跃时间与地区**：2026-12-02（North Pole Security Santa Advent 2026 Day 2 发布，作者 Pete Markowsky；援引 Jamf Threat Labs 发现与 macOS Tahoe 26.4 更新） · 全球 macOS（Tahoe 26.4+）终端 · 定量指标：原文未披露具体在野感染数量或涉案金额
* **涉事软件与样本**：恶意家族：`Atomic Stealer (AMOS)`；滥用协议与系统组件：`applescript://` URL Scheme、`Script Editor`（签名标识 `platform:com.apple.ScriptEditor2`）、`curl`（`platform:com.apple.curl`）、`zsh`、`Terminal`、`AppleScriptObjC`（`NSData`）；防御体系：Santa `2026.9+` 与 Workshop（CEL 进程标注规则）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：应对 Tahoe 26.4 粘贴告警的诱饵协议迁移

* **行为序列与强迫交互**：
  1. 自 macOS Tahoe 26.4 起，系统会在用户向 Terminal 粘贴可疑命令时弹出原生安全警告，压缩了传统剪贴板复制粘贴型 ClickFix 的成功率。
  2. 为规避终端粘贴拦截，Jamf Threat Labs 捕获的新型 ClickFix 放弃命令复制流程，转而在仿冒“释放磁盘空间”等教程/工具网页上部署绑定 `applescript://` 深链的“Execute”按钮。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 钓鱼页面伪装成清理或释放磁盘空间说明页（`"how to reclaim disk space"`），并在界面展示标记为 `"Execute"` 的按钮诱导用户点击。

#### 阶段 2：深链直唤 Script Editor 预填载荷跳过粘贴警告

* **行为序列与强迫交互**：
  1. 受害者点击 `"Execute"` 并确认浏览器跳转打开本地脚本编辑器后，系统直接启动 `Script Editor`（`platform:com.apple.ScriptEditor2`）并将 URL 中携带的恶意 AppleScript 预填至编辑器窗口。
  2. 整个载荷投递过程不经过系统剪贴板向 Terminal 粘贴的步骤，从而完全绕过 Tahoe 26.4 的终端粘贴警告防线。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：触发远程拉取窃密木马与进阶进程内绕过

* **行为序列与强迫交互**：
  1. 受害者在 Script Editor 中点击运行预填脚本，脚本静默调用 `curl` 并管道交付 `zsh` 下载执行 Atomic Stealer（AMOS）窃密载荷。
  2. 报告同时指出两条进阶逃逸变体：攻击脚本可调用 `AppleScriptObjC` 的 `NSData` 在进程内直接完成文件下载而不派生 `curl` 子进程；或通过 `tell application "Terminal"` 将 `curl` 置于 Terminal 进程树下执行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：Santa 2026.9+ CEL 进程血缘标注与宿主封禁

* **行为序列与强迫交互**：
  1. 借助 Santa `2026.9+` 与 Workshop 的 CEL 动态标注能力，为 `platform:com.apple.ScriptEditor2` 及其派生子进程打上 `script-editor` 标签。
  2. 仅针对携带 `script-editor` 标签的 `platform:com.apple.curl` 执行 `BLOCKLIST` 拦截，既切断 Script Editor 触发的远端载荷下载，又避免影响系统及其他合法工具日常调用 `curl`；对于无需使用 AppleScript 的企业终端，建议直接封禁 `platform:com.apple.ScriptEditor2` 使 `applescript://` 链接失去宿主。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Santa 2026.9+ CEL 血缘标注防御规则**：通过跨进程传播标签精确锁定从 Script Editor 衍生的网络下载行为，而不对通用命令行工具做一刀切封禁：
```cel
// SIGNINGID platform:com.apple.ScriptEditor2
add_annotation('script-editor', ALLOWLIST)

// SIGNINGID platform:com.apple.curl
has_annotation('script-editor') ? BLOCKLIST : ALLOWLIST
```
* **规则覆盖边界与残留绕过风险**：原文明确提示上述针对 `curl` 子进程的血缘拦截存在两类高阶绕过可能（`"A script can still download in-process with AppleScriptObjC (NSData), or tell Terminal to run the command, which puts curl under Terminal instead."`），因此在非开发岗位终端上直接对 `platform:com.apple.ScriptEditor2` 实施执行封禁仍是更彻底的防线。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ClickFix moving to applescript:// links | Santa Advent 2026 Day 2 - North Pole Security](https://northpole.security/advent/2026/2)
