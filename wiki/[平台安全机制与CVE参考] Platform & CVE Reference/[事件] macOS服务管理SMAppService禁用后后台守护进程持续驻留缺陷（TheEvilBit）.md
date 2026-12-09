# [事件] macOS服务管理SMAppService禁用后后台守护进程持续驻留缺陷（TheEvilBit）

* **攻击类型**：持久化与权限边界缺陷 · 服务管理状态不同步（BTM / `launchd`）
* **活跃时间与地区**：2023-09-28（安全研究披露，Apple Feedback ID `FB13206906`） · 影响 macOS Ventura 13.6（平台机制缺陷分析，原文未披露实际发案数或涉案金额）
* **涉事软件与样本**：macOS `SMAppService` 框架及后台任务管理（BTM）数据库；报告验证示例应用 `ScriptRunner`（包名 `com.csabafitzl.ScriptRunner`，开发者 `Csaba Fitzl`，TeamID `33YRLYRBYV`，内嵌守护进程 `com.csabafitzl.ScriptRunner.helper`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：应用包内后台守护进程注册与首次鉴权

* **行为序列与强迫交互**：
  1. 应用通过 macOS Ventura 引入的 `SMAppService` 接口注册登录项或启动守护进程，其配置文件与可执行文件保留在 `.app` 包内部（`Contents/Library/LaunchDaemons/` 与 `Contents/Resources/`），不再拷贝至传统系统目录 `/Library/Launch*` 或 `/Library/PrivilegedHelperTools/`。
  2. 用户首次在“系统设置”批准该后台项目并完成管理员认证后，守护进程即获 root 权限运行资格；此后即便应用注销并重新注册同一守护进程，系统也不再要求二次认证。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：用户于系统设置手动关闭后台开关

* **行为序列与强迫交互**：
  1. 用户在 macOS“系统设置 → 登录项”界面手动关闭对应应用的后台服务开关，界面呈现已停用状态。
  2. 后台任务管理数据库（BTM）将该守护进程记录的处置状态更新为 `enabled` 与 `disallowed` 并存（`[enabled, disallowed, visible, notified]`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：状态同步失效导致后台进程持续驻留

* **行为序列与强迫交互**：
  1. 在受影响的 macOS Ventura 13.6 版本中，尽管用户已在系统设置禁用该后台服务，系统并未将关联的 `launchd` 后台作业真正停用（缺陷编号 `FB13206906`）。
  2. 守护进程在设置界面“已关闭”的视觉表象下继续维持后台驻留，使用户误判可疑服务已被清除。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **包内持久化隐蔽面**：基于 `SMAppService` 的启动项以相对路径驻留在应用包内，仅监控传统 `/Library/Launch*` 路径的排查方案易产生盲区。
* **状态失配与防护特征**：一次批准后重复注册免二次鉴权，且缺陷版本存在 BTM `disallowed` 状态与 `launchd` 实际运行作业不同步的问题；防御侧应及时更新 macOS 版本，并交叉核查应用包内持久化声明、BTM 状态与实际存活后台进程。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [TheEvilBit (2023-09-28) — macOS Service Management: The SMAppService API Quick Notes](https://theevilbit.github.io/posts/smappservice)
