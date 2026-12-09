# [事件] OBTS v6 F-Secure披露macOS com.apple.quarantine隔离属性深层路径截断绕过Gatekeeper检查机制

* **攻击类型**：macOS Gatekeeper 安全机制绕过 / `com.apple.quarantine` 隔离扩展属性传播失效与路径截断规避
* **活跃时间与地区**：2023-10-12（Objective by the Sea v6 公开披露；其中 `CVE-2023-27943` 于 2023-01-17 发现并上报 Apple，2023-02-14 F-Secure 发布 Mac Endpoint Security 19.0 缓解更新，2023-03-24 Apple 发布 macOS Ventura 13.3 修复及安全公告 `HT213670`；另系统复盘归档解压路径截断漏洞 `CVE-2021-1810`） · 全球 macOS 终端（`CVE-2023-27943` 影响 macOS Ventura，macOS Monterey 不受影响） · 定量指标：原文未披露在野实际感染数量或涉案金额
* **涉事软件与样本**：研究披露方：`F-Secure macOS Endpoint Protection R&D`（Rasmus Sten & Arthur Valiev）；涉及漏洞与系统组件：`CVE-2023-27943`（`Launch Services`、`lsd`、`libquarantine.dylib`、`LSFileQuarantineEnabled`、`__LSSetProcessQuarantineProperties`、`qtn_proc_apply_to_self`）、`CVE-2021-1810`（`Archive Utility`、`AUQuarantineService`、`qtn_file_apply_to_path`、`fts_open()`）；关联验证场景应用：`Google Chrome`、`Safari`（内置自动解压组件）、`F-Secure TOTAL`；无关联本地下载实样

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：外部载荷下载投递与路径/配置边界触发

* **行为序列与强迫交互**：
  1. 在 `CVE-2021-1810` 归档截断场景中，攻击者构造包含超长隐藏路径与深层嵌套目录的恶意压缩包并投递至 macOS 终端；当 `Safari` 内置自动解压工具遇到超过 `PATH_MAX`（1024 字节）的路径时，会无错误提示静默放弃自动解压，进而引导用户或系统交由 `Archive Utility` 解包。
  2. 在 `CVE-2023-27943` 进程标志缺陷场景中，用户在受影响的 macOS Ventura（如 13.2.1）系统上，通过 `Info.plist` 启用了 `LSFileQuarantineEnabled` 标志的浏览器（如 `Google Chrome`）从互联网下载外部可执行文件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：系统隔离属性（`com.apple.quarantine`）传播失效

* **行为序列与强迫交互**：
  1. 针对 `CVE-2021-1810`，`Archive Utility` 在递归写入 `com.apple.quarantine` 扩展属性时调用 `qtn_file_apply_to_path()`，其路径处理对超长路径（实测生效失效区间位于约 894–909 字节路径长度）存在前缀计算偏差与类似 TOCTOU 的位置不一致问题，导致深层末端载荷处于允许系统执行的路径长度范围内却遗漏了隔离标记。
  2. 针对 `CVE-2023-27943`，受影响版本的 `Launch Services` 在应用自注册向内核传递进程隔离属性时，未能在 `LSFileQuarantineEnabled` 为 `true` 的场景下正确填充并传递隔离标志，导致该进程落地磁盘的所有文件均缺失 `com.apple.quarantine` 扩展属性。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：脱离隔离标记并免弹窗穿透 Gatekeeper 防线

* **行为序列与强迫交互**：
  1. 由于 macOS 高度依赖 `com.apple.quarantine` 扩展属性作为激活 `Gatekeeper` 签名验证与 Apple 公证审查的核心单一信号，未携带该属性的恶意可执行文件或应用包在启动时不再触发 Gatekeeper 拦截弹窗。
  2. 同样依赖隔离属性变化触发安全评价的端侧防护组件亦可能因缺乏外部来源信号而错过首次检出时机。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：系统补丁修复与端侧多层信号校验建议

* **行为序列与强迫交互**：
  1. 针对 `CVE-2021-1810`，Apple 新增独立服务进程 `AUQuarantineService` 负责归档隔离打标，通过移除 `fts_open()` 的 `FTS_NOCHDIR` 标志允许切换工作目录以相对路径正确施加扩展属性；针对 `CVE-2023-27943`，Apple 于 macOS Ventura 13.3 修正了进程隔离标志传递逻辑。
  2. F-Secure 指出，安全体系不应将 `com.apple.quarantine` 作为识别外部来源的唯一信任边界，端侧检测需在常见主流软件上下文及超长路径边界处独立补验代码签名与公证状态。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **`Launch Services` 进程隔离属性传递路径（`CVE-2023-27943`）**：应用通过 `__LSApplicationCheckIn` 向 `lsd` 注册并经 `__LSRegisterSelf` 调用 `__LSSetProcessQuarantineProperties`，随后由 `libquarantine.dylib` 中的 `qtn_proc_apply_to_self` 封装 `qtn_proc_apply_to_pid` 系统调用通知内核；macOS 13.2.1 与 13.3 beta 2 的二进制及调试比对显示，漏洞版本在依赖 `__qtn_proc_set_flags` 填充隔离标志时出现逻辑缺失，导致开启 `LSFileQuarantineEnabled` 的进程所触及文件无法继承隔离属性。
* **`Archive Utility` 遍历选项防御性修复（`CVE-2021-1810`）**：修复前后对比显示，新版 `AUQuarantineService` 将传入 `fts_open()` 的标志位掩码由 `0x1c` 调整为 `0x18`（即去除 `FTS_NOCHDIR` 标志 `0x004`），使遍历过程可通过 `chdir()` 实时更新当前工作目录（`cwd`），避免传递超过 `PATH_MAX`（1024 字节）的绝对路径导致 `qtn_file_apply_to_path()` 调用失败：
```c
// 修复思路对比：移除 FTS_NOCHDIR (0x004) 允许 fts 遍历时切换 cwd，避开 PATH_MAX 截断
// 漏洞版本 fts_open() option flags: 0x1c (包含 FTS_NOCHDIR)
// 修复版本 fts_open() option flags: 0x18 (移除 FTS_NOCHDIR，配合 chdir() 使用相对路径打标)
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [macOS Gatekeeper & Quarantine Extended Attributes Bypass Research - OBTS v6 (F-Secure)](https://objectivebythesea.org/v6/talks/OBTS_v6_aRasmus_aValiev.pdf)
