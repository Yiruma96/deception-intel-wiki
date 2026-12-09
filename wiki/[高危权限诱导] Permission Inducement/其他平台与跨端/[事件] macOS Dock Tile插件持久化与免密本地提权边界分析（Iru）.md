# [事件] macOS Dock Tile 插件持久化与免密本地提权边界分析（Iru）

* **攻击类型**：持久化与本地权限提升（Persistence / Privilege Escalation）
* **活跃时间与地区**：2024-07-19 公开披露（PoC 验证日志记录于 2023-10-02，Apple 于 macOS Sonoma 14.4 修复） · 全球 macOS 多用户及虚拟机共享目录环境 · 原文未披露野外感染量与经济损失指标
* **涉事软件与样本**：macOS 原生 Dock Tile Plugins 机制（自 macOS Snow Leopard 10.6 引入，示例含 FaceTime Dock 插件与系统进程 `com.apple.dock.external.extra.arm64`）、研究者验证概念组件 `DuckDockTilePlugin`；关键扫描目录包括 `/Users/Shared` 及系统/用户标准应用目录

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：利用共享目录投递插件载体

* **行为序列与强迫交互**：
  1. 本地低权限标准用户将内含 Dock Tile 插件且不含隔离（quarantine）属性的应用放置于多用户可见的系统扫描目录（如 `/Users/Shared`）。
  2. 在启用共享文件夹的虚拟机场景下，向宿主机对应共享目录投放同类应用亦可具备自动加载前提。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 1 实景（报告原图）：macOS FaceTime 应用依托 Dock Tile 插件在未运行状态下于程序坞右键菜单动态展示最近通话列表](../../assets/report_screenshots/p1_perm/www-iru-com-dcfa21599a_a3165dbf.png)

#### 阶段 2：用户登录触发系统进程隐蔽加载

* **行为序列与强迫交互**：
  1. 当管理员用户登录 macOS 或应用图标加入 Dock 时，系统 Dock 进程自动扫描固定目录列表并加载其中应用的 Dock Tile 插件。
  2. 加载完全依托系统原生图标渲染机制完成，不产生新增登录项通知或密码授权弹窗。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：跨用户上下文执行与权限提升

* **行为序列与强迫交互**：
  1. 目标插件被载入管理员用户对应的 `com.apple.dock.external.extra.arm64` 进程上下文执行，实现从标准用户向管理员用户的本地权限提升及持久化驻留。
  2. 若应用文件带有隔离属性，则受 Gatekeeper 约束而无法自动触发执行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **目录扫描边界缺陷**：系统 `LPAppSource` 初始化逻辑将 `/Users/Shared` 纳入与 `/Applications` 同等的自动扫描路径，且早期未区分应用部署者与当前登录用户身份，致使共享目录内的插件可在高权限用户登录时跨上下文执行。
* **官方修复机制（macOS Sonoma 14.4）**：Apple 新增 `AppDataContainer` 校验流程，在加载前调用 `containermanagerd` 查询当前用户是否已为目标主应用建立独立数据容器；仅当当前用户曾亲自运行过主应用本体时才放行插件加载，从根本上阻断跨用户提权与基于共享目录的虚拟机逃逸路径。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Iru (2024-07-19) — Dock Tile Plugins Could Be Used to Escalate Privileges](https://www.iru.com/blog/dock-tile-plugins-persistence)
